"""HTTP-слой: единая точка запросов к API Lenza.

Особенности:
  * retry с экспоненциальным backoff на 429 и 5xx (идемпотентные методы и POST,
    который у Lenza не создаёт дублей при сетевом сбое до ответа);
  * ошибки API (`{"errCode":..,"errMsg":..}`) и HTTP-ошибки разделены;
  * не-JSON тело (HTML от прокси, пустой ответ) не роняет сервер трейсбеком.
"""

import logging
import time

import requests

from . import config, parsing

log = logging.getLogger("lenza")

# Коды, при которых имеет смысл повторить запрос
_RETRY_STATUS = {429, 500, 502, 503, 504}


class LenzaError(RuntimeError):
    """Ошибка обращения к API Lenza."""


class LenzaAuthError(LenzaError):
    """Токен недействителен или нет доступа (401/403)."""


class LenzaNotFound(LenzaError):
    """Объект не найден либо недоступен (404)."""


_session = None


def _get_session():
    global _session
    if _session is None:
        _session = requests.Session()
        _session.headers.update({
            "token": config.require_token(),
            "Accept": "application/json",
        })
    return _session


def _parse_body(resp, method, path):
    """Тело ответа как объект. Не-JSON превращаем в понятную ошибку, а не в трейсбек."""
    if not resp.content:
        return {}
    try:
        return resp.json()
    except ValueError:
        snippet = resp.text[:200].replace("\n", " ")
        if resp.status_code != 200:
            raise LenzaError(
                f"HTTP {resp.status_code} [{method} {path}]: тело не JSON: {snippet}"
            ) from None
        raise LenzaError(
            f"Ответ не JSON [{method} {path}]: {snippet}"
        ) from None


def _raise_for_payload(data, resp, method, path):
    """Поднимает ошибку по телу/статусу. Учитывает, что errCode бывает равен 0."""
    err_code = err_msg = None
    if isinstance(data, dict) and "errCode" in data:
        err_code = data.get("errCode")
        err_msg = data.get("errMsg")
    elif resp.status_code == 200:
        return  # успех, тело может быть списком/строкой/числом

    where = f"[{method} {path}]"
    if err_code is None:
        # Ошибка HTTP без структурированного тела (в т.ч. когда тело — список)
        text = data if isinstance(data, (str, int, float)) else str(data)[:200]
        msg = f"HTTP {resp.status_code} {where}: {text}"
    else:
        msg = f"{err_code} {where}: {err_msg}"

    if resp.status_code in (401, 403):
        raise LenzaAuthError(msg)
    if resp.status_code == 404:
        raise LenzaNotFound(msg)
    raise LenzaError(msg)


def request(method, path, *, params=None, json_body=None, data=None,
            files=None, raw=False, retries=None):
    """Запрос к API. Возвращает содержимое поля `response` либо тело целиком.

    Повторяет при 429/5xx и сетевых сбоях (config.RETRIES попыток, либо
    указанное retries). raw=True — вернуть тело текстом как есть (не-JSON
    ответы вроде CSV экспорта задач); ошибки HTTP разбираются как обычно.
    """
    url = f"{config.BASE_URL}{path}"
    headers = {"Content-Type": "application/json"} if json_body is not None else {}
    last_err = None
    attempts = config.RETRIES if retries is None else max(1, int(retries))

    for attempt in range(attempts):
        try:
            resp = _get_session().request(
                method, url, params=params, json=json_body, data=data,
                files=files, headers=headers, timeout=config.TIMEOUT)
        except requests.RequestException as e:
            last_err = LenzaError(f"Сетевая ошибка [{method} {path}]: {e}")
            if attempt + 1 < attempts:
                delay = config.BACKOFF_BASE * (2 ** attempt)
                log.warning("%s %s: %s, повтор через %.1fс", method, path, e, delay)
                time.sleep(delay)
                continue
            raise last_err from e

        if resp.status_code in _RETRY_STATUS and attempt + 1 < attempts:
            delay = config.BACKOFF_BASE * (2 ** attempt)
            retry_after = resp.headers.get("Retry-After")
            if retry_after:
                try:
                    delay = max(delay, float(retry_after))
                except ValueError:
                    pass
            log.warning("%s %s -> HTTP %s, повтор через %.1fс",
                        method, path, resp.status_code, delay)
            time.sleep(delay)
            continue

        if raw:
            if resp.status_code != 200:
                body = _parse_body(resp, method, path)
                _raise_for_payload(body, resp, method, path)
            # HTTP 200 с JSON-конвертом ошибки: не отдавать его как данные
            if resp.content[:1] == b"{":
                try:
                    body = resp.json()
                except ValueError:
                    body = None
                if isinstance(body, dict) and "errCode" in body:
                    _raise_for_payload(body, resp, method, path)
            return resp.text

        body = _parse_body(resp, method, path)
        _raise_for_payload(body, resp, method, path)
        return body.get("response", body) if isinstance(body, dict) else body

    raise last_err or LenzaError(f"Не удалось выполнить [{method} {path}]")


def get(path, params=None):
    return request("GET", path, params=params)


def post(path, body=None):
    return request("POST", path, json_body=body if body is not None else {})


def patch(path, body=None):
    return request("PATCH", path, json_body=body if body is not None else {})


def put(path, body=None, params=None):
    if body is None:
        return request("PUT", path, params=params)
    return request("PUT", path, json_body=body, params=params)


def delete(path, params=None):
    return request("DELETE", path, params=params)


# Потолок страницы у GET /message. Проверено на живом API: при limit > 30
# сервер молча откатывается на свой default 15, ошибки не возвращая.
MESSAGE_PAGE_MAX = 30


def paginate_messages(chat_hash, want, before_ts=None, page_size=None):
    """История чата с курсором по времени, глубина не ограничена одной страницей.

    Раньше сообщения читались через `/message/{hash}/list`, который не
    принимает limit и отдаёт ленту вокруг первого непрочитанного — потолок
    был ~60 сообщений. `GET /message` даёт настоящую пагинацию.

    Курсор `date` — секунды UTC, отбор строго «раньше». Из-за секундной
    точности окно берётся с запасом на одну секунду, а дубли снимаются по
    hash: иначе сообщение, попавшее на стык страниц внутри одной секунды,
    терялось молча. Сообщения сверх page_size в пределах одной секунды
    недостижимы — предел самого API.
    """
    page_size = clamp(page_size or MESSAGE_PAGE_MAX, MESSAGE_PAGE_MAX,
                      MESSAGE_PAGE_MAX)
    # запас в сутки: date в будущем допустим, так забираем и самые свежие
    cursor = int(before_ts) if before_ts else int(time.time()) + 86400
    seen, out = set(), []
    # Страховка от разгона: на страницу нужен один запрос, плюс возможный
    # повтор на стыке секунды. Всё сверх этого — признак того, что курсор
    # не сходится, и лучше вернуть собранное, чем молотить API.
    budget = -(-want // page_size) * 2 + 10

    while len(out) < want and budget > 0:
        budget -= 1
        page = get("/message", {"subject_hash": chat_hash, "limit": page_size,
                                "sort": "desc", "date": cursor})
        items = [m for m in (page.get("item") if isinstance(page, dict) else page)
                 or [] if isinstance(m, dict)]
        if not items:
            break

        fresh = [m for m in items if m.get("hash") not in seen]
        oldest_sec = min((to_seconds(parsing.raw_ts(m)) for m in items), default=0)
        if not oldest_sec:
            break

        if fresh:
            for m in fresh:
                seen.add(m.get("hash"))
                out.append(m)
                if len(out) >= want:
                    return out
            # +1 секунда перекрытия, чтобы не потерять стык внутри секунды
            next_cursor = oldest_sec + 1
        else:
            # Вся страница уже виденная — значит в этой секунде сообщений
            # больше, чем вмещает страница, и остальные недостижимы:
            # любое окно, включающее их, возвращает те же верхние.
            log.warning("пагинация: в секунде %s сообщений больше %s, часть "
                        "недостижима (предел API)", oldest_sec, page_size)
            next_cursor = oldest_sec

        if next_cursor >= cursor:
            next_cursor = cursor - 1
        cursor = next_cursor
        if cursor <= 0:
            break

    return out


def to_seconds(raw):
    """Метку Lenza (сек/мс/мкс) приводит к секундам Unix."""
    if not raw:
        return 0
    val = float(raw)
    # порог 1e11 — секунды до 5138 года, всё выше это мс или мкс
    while val > 1e11:
        val /= 1000.0
    return int(val)


def clamp(value, default, maximum, minimum=1):
    """Ограничивает limit рамками API. Дефекты вида HTTP 400 при limit>50."""
    try:
        n = int(value)
    except (TypeError, ValueError):
        return default
    return max(minimum, min(n, maximum))


class TTLCache:
    """Примитивный кэш с временем жизни. Один механизм для профиля и чатов."""

    def __init__(self, ttl):
        self.ttl = ttl
        self._ts = 0.0
        self._data = None

    def get(self, loader, force=False):
        now = time.monotonic()
        if not force and self._data is not None and now - self._ts < self.ttl:
            return self._data
        self._data = loader()
        self._ts = now
        return self._data

    def clear(self):
        self._ts = 0.0
        self._data = None
