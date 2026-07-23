"""MCP-сервер Lenza — чтение и запись сообщений, реакций, quote-reply.

Конфиг (приоритет по убыванию):
  1. Переменные окружения: LENZA_TOKEN, LENZA_BASE_URL, LENZA_DOMAIN
  2. config.json рядом с сервером {"token","base_url","domain"}
"""

import json
import os
import re
import time
import requests
from datetime import datetime, timezone
from mcp.server.fastmcp import FastMCP

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

_cfg = {}
_cfg_path = os.path.join(BASE_DIR, "config.json")
if os.path.exists(_cfg_path):
    with open(_cfg_path, encoding="utf-8") as _f:
        _cfg = json.load(_f)

TOKEN = os.environ.get("LENZA_TOKEN") or _cfg.get("token", "")
if not TOKEN:
    raise RuntimeError(
        "Токен не задан. Установите переменную окружения LENZA_TOKEN "
        "или добавьте 'token' в config.json рядом с сервером."
    )
BASE_URL = (os.environ.get("LENZA_BASE_URL")
            or _cfg.get("base_url", "https://api.lenzaos.com")).rstrip("/")
DOMAIN = os.environ.get("LENZA_DOMAIN") or _cfg.get("domain", "thefirstbit")

mcp = FastMCP("lenza")

_UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE)


# ---------- HTTP-слой (единый) ----------

_session = requests.Session()
_session.headers.update({"token": TOKEN, "Accept": "application/json"})


def _request(method, path, *, params=None, json_body=None):
    """Единый HTTP-запрос. RuntimeError при сетевой ошибке или ошибке API."""
    hdrs = {"Content-Type": "application/json"} if json_body is not None else {}
    try:
        r = _session.request(method, f"{BASE_URL}{path}", params=params,
                             json=json_body, headers=hdrs, timeout=30)
    except requests.RequestException as e:
        raise RuntimeError(f"Сетевая ошибка [{method} {path}]: {e}") from e
    data = r.json() if r.content else {}
    if r.status_code != 200 or "errCode" in data:
        raise RuntimeError(
            f"{data.get('errCode', r.status_code)}: {data.get('errMsg', data)}")
    return data.get("response", data)


def _get(path, params=None):
    return _request("GET", path, params=params)


def _post(path, body):
    return _request("POST", path, json_body=body)


def _patch(path, body):
    return _request("PATCH", path, json_body=body)


# ---------- Парсинг ----------

def _raw_ts(m):
    """Сырое время сообщения (микросекунды эпохи), для сортировки."""
    return m.get("created_at_ms") or m.get("created_at") or 0


def _ts_to_iso(ts):
    """Время эпохи (мкс/мс/с) → ISO-8601 UTC. None-безопасно."""
    if not ts:
        return None
    if ts > 1e15:      # микросекунды (Lenza отдаёт именно их)
        ts = ts / 1_000_000
    elif ts > 1e12:    # миллисекунды
        ts = ts / 1000
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


def _text(msg):
    """Извлекает чистый текст из поля message (JSON-строка с text+entities)."""
    raw = msg.get("message", "")
    if not isinstance(raw, str):
        return str(raw)
    try:
        return json.loads(raw).get("text", raw)
    except (json.JSONDecodeError, TypeError):
        return raw


def _slim_message(m):
    """Облегчённое представление сообщения для ответа LLM. Время — ISO-8601 UTC."""
    user = m.get("user") or {}
    if isinstance(user, list):
        user = user[0] if user else {}
    return {
        "hash": m.get("hash"),
        "chat": m.get("subject_title") or m.get("subject_hash"),
        "author": user.get("nickname") or user.get("login"),
        "date": _ts_to_iso(_raw_ts(m)),
        "text": _text(m),
        "is_changed": m.get("is_changed"),
        "attachments": len(m.get("attachments") or m.get("files") or []),
    }


def _slim_messages(items):
    return [_slim_message(m) for m in items if isinstance(m, dict)]


def _newest_first(items, limit=None):
    """Сортирует сообщения newest-first по сырому времени. /list может вернуть
    ленту, центрированную на первом непрочитанном, — сортировка это выравнивает."""
    ordered = sorted((m for m in items if isinstance(m, dict)),
                     key=_raw_ts, reverse=True)
    return ordered[:limit] if limit else ordered


_chats_cache = {"ts": 0.0, "data": None}
_CHATS_TTL = 45  # сек


def _all_chats(force=False):
    """Полный список чатов (hash -> чат) из /chat/get. Кэш на _CHATS_TTL сек."""
    now = time.monotonic()
    if not force and _chats_cache["data"] is not None \
            and now - _chats_cache["ts"] < _CHATS_TTL:
        return _chats_cache["data"]
    data = _get("/chat/get", {"no_counters": "true"})
    items = (data.get("created") or []) if isinstance(data, dict) else []
    result = {c.get("hash"): c for c in items if isinstance(c, dict)}
    _chats_cache.update(ts=now, data=result)
    return result


# ---------- Инструменты ----------

@mcp.tool()
def lenza_get_unread(only_mentions: bool = False, limit_per_chat: int = 3) -> list:
    """Непрочитанные сообщения по чатам, свежие сверху.

    only_mentions=False — все непрочитанные чаты. True — ИСКЛЮЧАЕТ личные (private),
    оставляя только группы/каналы (это НЕ фильтр по @-упоминаниям; для упоминаний
    используй lenza_get_activity(activity_type="MENTION")).
    Возвращает по limit_per_chat последних сообщений каждого чата.
    """
    unread = _get("/message/unread") or []
    chats = _all_chats()
    result = []
    for c in unread:
        ch = chats.get(c.get("hash"), {})
        ctype = str(ch.get("type", "")).lower()
        if only_mentions and ctype == "private":
            continue
        try:
            items = _get(f"/message/{c['hash']}/list")
        except RuntimeError:
            # некоторые типы (bot_assistant) не отдают историю / сеть — пропускаем
            continue
        items = items if isinstance(items, list) else []
        result.append({
            "chat_hash": c.get("hash"),
            "chat_title": ch.get("title") or c.get("title") or "(личный чат)",
            "type": ctype or None,
            "messages": _slim_messages(_newest_first(items, limit_per_chat)),
        })
    return result


@mcp.tool()
def lenza_get_chats(kind: str = "all", limit: int = 100) -> list:
    """Список чатов. kind: all | private | group | channel | bot."""
    chats = _all_chats()
    out = []
    for h, c in chats.items():
        t = str(c.get("type", "")).lower()
        if kind != "all":
            if kind == "channel" and not t.startswith("channel"):
                continue
            elif kind == "bot" and not t.startswith("bot"):
                continue
            elif kind == "private" and t != "private":
                continue
            elif kind == "group" and t != "group":
                continue
        out.append({
            "hash": h,
            "title": c.get("title") or "(личный чат)",
            "type": t or None,
            "hidden": bool(c.get("hidden_at")),
        })
    return out[:limit]


@mcp.tool()
def lenza_get_chat_info(chat_hash: str, include_users: bool = True) -> dict:
    """Информация о чате по hash + опционально список участников."""
    info = _get(f"/chat/{chat_hash}")
    result = {"info": info}
    if include_users:
        users = _get(f"/chat/{chat_hash}/users") or []
        result["users"] = [
            {
                "hash": u.get("hash"),
                "nickname": u.get("nickname"),
                "login": u.get("login"),
                "domain": u.get("domain"),
            }
            for u in (users if isinstance(users, list) else [])
            if isinstance(u, dict)
        ]
    return result


@mcp.tool()
def lenza_get_messages(chat_hash: str, limit: int = 20) -> list:
    """Последние сообщения чата (текст, автор, дата, вложения), свежие сверху.

    ВНИМАНИЕ: эндпоинт /list сам не поддерживает параметр количества и
    возвращает ~30-60 сообщений (лента вокруг первого непрочитанного либо
    30 последних). limit применяется на клиенте ПОСЛЕ сортировки newest-first,
    поэтому реальный потолок — то, что вернул API (обычно ≤60). Для более
    глубокой прокрутки используй lenza_get_messages_page с якорем.
    """
    items = _get(f"/message/{chat_hash}/list")
    items = items if isinstance(items, list) else []
    return _slim_messages(_newest_first(items, limit))


@mcp.tool()
def lenza_search_messages(query: str, search_type: str = "MESSAGE",
                          chat_hash: str = None, limit: int = 20) -> dict:
    """Поиск по тексту. search_type: MESSAGE|FILE|CONTACT|THREAD|ALL.
    chat_hash — ограничить конкретным чатом."""
    if chat_hash:
        data = _get(f"/search/chat/{chat_hash}", {"s": query, "limit": limit})
    else:
        data = _get("/search", {"s": query, "type": search_type, "limit": limit})
    if not isinstance(data, dict):
        return {"results": data}
    out = {}
    for key in ("messages", "files", "contacts", "threads"):
        val = data.get(key)
        if not val:
            continue
        if key == "messages":
            out[key] = _slim_messages(val)
        elif key == "files":
            out[key] = [{"filename": f.get("filename"), "url": f.get("url"),
                         "chat": f.get("subject_hash")} for f in val]
        elif key == "contacts":
            out[key] = [{"nickname": c.get("nickname"), "login": c.get("login"),
                         "hash": c.get("hash")} for c in val]
        else:
            out[key] = val
    return out


@mcp.tool()
def lenza_get_user(login_or_hash: str) -> dict:
    """Профиль пользователя по login, login@domain или hash (uuid)."""
    if _UUID_RE.match(login_or_hash):
        return _get(f"/user/{login_or_hash}")
    if "@" not in login_or_hash:
        # API ждёт login@domain; пробуем домен из конфига, потом как есть
        try:
            return _get(f"/user/by-login/{login_or_hash}@{DOMAIN}")
        except RuntimeError:
            return _get(f"/user/by-login/{login_or_hash}")
    return _get(f"/user/by-login/{login_or_hash}")


@mcp.tool()
def lenza_get_chat_users(chat_hash: str, search: str = None) -> list:
    """Участники чата. search — подстрока для фильтра по имени/логину."""
    params = {"s": search} if search else {}
    users = _get(f"/chat/{chat_hash}/users", params) or []
    return [
        {"hash": u.get("hash"), "nickname": u.get("nickname"),
         "login": u.get("login"), "domain": u.get("domain")}
        for u in (users if isinstance(users, list) else [])
        if isinstance(u, dict)
    ]


@mcp.tool()
def lenza_get_contacts() -> list:
    """Список контактов пользователя."""
    data = _get("/user")
    users = (data.get("created") or []) if isinstance(data, dict) else (data or [])
    return [
        {"hash": u.get("hash"), "nickname": u.get("nickname"),
         "login": u.get("login"), "domain": u.get("domain"),
         "email": u.get("email")}
        for u in users
        if isinstance(u, dict)
    ]


@mcp.tool()
def lenza_get_attachments(chat_hash: str, limit: int = 50) -> list:
    """Файлы чата: имя, тип, url, размер."""
    data = _get(f"/chat/{chat_hash}/attachments", {"limit": limit})
    items = data.get("items") if isinstance(data, dict) else data
    return [
        {"name": f.get("name"), "mime": f.get("mime_type"), "url": f.get("url"),
         "size": f.get("size"), "message_hash": f.get("message_hash")}
        for f in (items or [])
        if isinstance(f, dict)
    ]


@mcp.tool()
def lenza_get_pinned_messages(chat_hash: str) -> list:
    """Закреплённые сообщения чата."""
    items = _get(f"/message/chat/{chat_hash}/pin") or []
    items = items if isinstance(items, list) else []
    return _slim_messages(items)


@mcp.tool()
def lenza_get_notices() -> list:
    """Оповещения (ремайндеры) пользователя."""
    return _get("/notice") or []


@mcp.tool()
def lenza_get_unread_count() -> dict:
    """Счётчик непрочитанных сообщений профиля."""
    return _get("/profile/count_unread") or {}


# ---------- Расширенное чтение (батч 2) ----------

@mcp.tool()
def lenza_get_profile() -> dict:
    """Твой профиль (hash, login, nickname). Нужен чтобы отличать 'мои' упоминания."""
    return _get("/profile") or {}


@mcp.tool()
def lenza_get_activity(activity_type: str = "ALL", unread: bool = False,
                       limit: int = 50) -> list:
    """Панель активности: упоминания, треды, реакции, приложения.
    activity_type: ALL | MENTION | THREAD | REACTION | APPLICATION.
    unread=True — только непрочитанные. Точный источник 'где меня звали'."""
    return _get("/chat/activity", {
        "type": activity_type,
        "unread": str(unread).lower(),
        "limit": limit,
    }) or []


@mcp.tool()
def lenza_get_messages_page(message_hash: str, direction: str = "current",
                            limit: int = 15) -> list:
    """Листать историю вокруг сообщения. direction: prev | next | current.
    current = 15 назад + само + 15 вперёд. message_hash — якорь."""
    if direction not in ("prev", "next", "current"):
        direction = "current"
    data = _get(f"/message/{message_hash}/{direction}", {"limit": limit})
    items = (data.get("item") or []) if isinstance(data, dict) else (data or [])
    return _slim_messages(items)


@mcp.tool()
def lenza_count_messages(chat_hash: str, from_ts: int, to_ts: int) -> dict:
    """Количество сообщений в чате за период.
    from_ts/to_ts — Unix-время в СЕКУНДАХ (10 знаков). ВНИМАНИЕ: поле date в
    выдаче других инструментов — ISO-строка, а сырое время API — в микросекундах;
    сюда передавай именно секунды, иначе промах."""
    return _get("/message/count/from_to", {
        "subject_hash": chat_hash, "from": from_ts, "to": to_ts,
    }) or {}


@mcp.tool()
def lenza_get_last_messages_multi(chat_hashes: list) -> list:
    """Последние сообщения сразу по нескольким чатам (батч).
    chat_hashes — список hash чатов. Для саммари 'по всем каналам'."""
    params = [("hash", h) for h in chat_hashes]
    return _request("GET", "/chat/last_messages", params=params) or []


@mcp.tool()
def lenza_get_common_chats(user_hash: str) -> list:
    """Общие чаты с пользователем — 'с кем обсуждали' по конкретному человеку."""
    return _get(f"/user/{user_hash}/chat/together") or []


@mcp.tool()
def lenza_get_online_status(user_hashes: list) -> dict:
    """Дата последнего онлайна пользователей (батч по списку hash)."""
    params = [("hash", h) for h in user_hashes]
    return _request("GET", "/user/online/last", params=params) or {}


@mcp.tool()
def lenza_get_who_read(message_hash: str) -> list:
    """Кто прочитал сообщение."""
    return _get(f"/message/{message_hash}/who_read") or []


@mcp.tool()
def lenza_get_chat_links(chat_hash: str, search: str = None) -> list:
    """Ссылки, которыми делились в чате. search — подстрока."""
    params = {"s": search} if search else {}
    return _get(f"/chat/{chat_hash}/links", params) or []


# ---------- Запись: сообщения, реакции, quote-reply ----------


def _content(text, entities=None):
    """Формирует content сообщения в нативном JSON-формате Lenza.
    Без этого сообщение сохраняется как plain text и некоторые функции
    (треды) ведут себя некорректно в клиенте."""
    ents = [{"type": "MessageParagraph", "offset": 0, "length": len(text)}]
    if entities:
        ents.extend(entities)
    return json.dumps({"text": text, "entities": ents, "version": 2},
                      ensure_ascii=False)


def _mention_entities(chat_hash, text, mentions):
    """Строит MENTION-entities для текста. mentions — список:
    {"user_hash": "<uuid>" | "all", "text": "@Арсен Хасанов"}.
    text — подстрока-метка в тексте сообщения; если не найдена, дописывается в конец.
    Возвращает (итоговый_текст, entities)."""
    entities = []
    for mn in mentions or []:
        uid = mn.get("user_hash", "")
        placeholder = mn.get("text") or ("@" + uid)
        idx = text.find(placeholder)
        if idx < 0:
            text = text + " " + placeholder if text else placeholder
            idx = len(text) - len(placeholder)
        entities.append({
            "type": "MENTION",
            "id": uid,
            "mentionType": "allChat" if uid == "all" else "contact",
            "chatHash": chat_hash,
            "offset": idx,
            "length": len(placeholder),
        })
    return text, entities


def _parse_rich_text(raw_text):
    """Автоматически парсит HTML/Markdown теги из текста и возвращает (чистый_текст, entities).

    Поддерживает:
      <b>жирный</b> или **жирный** -> MessageEntityBold
      <i>курсив</i> или *курсив* -> MessageEntityItalic
      <u>подчеркнутый</u> -> MessageEntityUnderline
      <s>зачеркнутый</s> или ~~зачеркнутый~~ -> MessageEntityStrikethrough
      <code>код</code> или `код` -> MessageEntityCode
      <pre>блок кода</pre> или ```блок кода``` -> MessageEntityCodeBlock
      <h1>заголовок</h1> или # заголовок -> MessageEntityHeader
      <blockquote>цитата</blockquote> -> MessageEntityBlockquote
      [текст ссылки](https://url.com) -> MessageEntityLink
    """
    clean_text = raw_text
    entities = []

    # Simple regex parser for HTML-style tags
    tag_map = {
        'b': 'MessageEntityBold',
        'strong': 'MessageEntityBold',
        'i': 'MessageEntityItalic',
        'em': 'MessageEntityItalic',
        'u': 'MessageEntityUnderline',
        's': 'MessageEntityStrike',
        'strike': 'MessageEntityStrike',
        'del': 'MessageEntityStrike',
        'code': 'MessageEntityCode',
        'pre': 'MessageEntityCodeBlock',
        'blockquote': 'MessageEntityBlockquote',
        'h1': 'MessageEntityHeader',
    }

    # 1. Parse markdown links [text](url)
    link_pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    while True:
        m = link_pattern.search(clean_text)
        if not m:
            break
        label, url = m.group(1), m.group(2)
        start, end = m.span()
        clean_text = clean_text[:start] + label + clean_text[end:]
        entities.append({
            "type": "MessageEntityTextUrl",
            "offset": start,
            "length": len(label),
            "url": url,
            "isBolder": False,
            "isNoPreview": False,
        })

    # 2. Parse HTML tags
    html_pattern = re.compile(r'<(/?[a-zA-Z0-9]+)[^>]*>')
    stack = []
    idx_shift = 0
    final_text = ""

    # Process tags iteratively
    pos = 0
    for match in html_pattern.finditer(clean_text):
        tag_str = match.group(0)
        tag_name = match.group(1).lower()
        start, end = match.span()

        final_text += clean_text[pos:start]

        if not tag_name.startswith('/'):
            # Opening tag
            if tag_name in tag_map:
                stack.append((tag_name, len(final_text)))
        else:
            # Closing tag
            open_tag = tag_name[1:]
            if stack and stack[-1][0] == open_tag:
                t_name, t_start = stack.pop()
                t_len = len(final_text) - t_start
                ent_type = tag_map[t_name]
                ent_item = {
                    "type": ent_type,
                    "offset": t_start,
                    "length": t_len
                }
                if ent_type == "MessageEntityCodeBlock":
                    snippet = final_text[t_start:t_start + t_len]
                    ent_item["lang"] = "undefined"
                    ent_item["lines"] = [l + "\n" for l in snippet.splitlines()]
                entities.append(ent_item)

        pos = end

    final_text += clean_text[pos:]

    if not entities:
        entities = [{"type": "MessageParagraph", "offset": 0, "length": len(final_text)}]
    else:
        # Prepend paragraph entity if missing
        if not any(e.get("type") == "MessageParagraph" for e in entities):
            entities.insert(0, {"type": "MessageParagraph", "offset": 0, "length": len(final_text)})

    return final_text, entities


@mcp.tool()
def lenza_send_message(chat_hash: str, text: str,
                       attachment_hashes: list = None,
                       mentions: list = None) -> dict:
    """Отправить сообщение в чат. Автоматически поддерживает HTML/Markdown разметку:
    <b>жирный</b>, <i>курсив</i>, <u>подчеркнутый</u>, <s>зачеркнутый</s>,
    <code>код</code>, <pre>блок кода</pre>, <h1>заголовок</h1>, <blockquote>цитата</blockquote>,
    [текст ссылки](https://url).
    """
    clean_text, parsed_entities = _parse_rich_text(text)
    clean_text, mention_entities = _mention_entities(chat_hash, clean_text, mentions)
    all_entities = parsed_entities + mention_entities
    body = {"subject_hash": chat_hash,
            "content": _content(clean_text, all_entities)}
    if attachment_hashes:
        body["attachments"] = attachment_hashes
    return _post("/message", body)


@mcp.tool()
def lenza_send_formatted_message(chat_hash: str, text: str,
                                 styles: list = None,
                                 mentions: list = None) -> dict:
    """Отправить форматированное сообщение (Rich Text) в точном формате Lenza GUI.

    styles — список элементов форматирования и списков:
      [{"type": "bold"|"italic"|"underline"|"strikethrough"|"code"|"code_block"|"quote"|"h1"|"link"|"unordered_list"|"ordered_list",
        "target": "подстрока для стилизации", "url": "https://...", "language": "sql", "items": ["пункт 1", "пункт 2"]}]
    Позицию лучше задавать через "target" (подстрока из text) — offset/length
    вычисляются сами. Ручные "offset"/"length" — fallback, если target не найден.
    """
    text, entities = _mention_entities(chat_hash, text, mentions)
    style_map = {
        "bold": "MessageEntityBold",
        "italic": "MessageEntityItalic",
        "underline": "MessageEntityUnderline",
        "strikethrough": "MessageEntityStrike",
        "strike": "MessageEntityStrike",
        "code": "MessageEntityCode",
        "code_block": "MessageEntityCodeBlock",
        "quote": "MessageEntityBlockquote",
        "h1": "MessageEntityHeader",
        "header": "MessageEntityHeader",
        "link": "MessageEntityTextUrl",
        "unordered_list": "MessageUnorderedList",
        "bullet_list": "MessageUnorderedList",
        "ordered_list": "MessageOrderedList",
        "numbered_list": "MessageOrderedList",
    }
    for st in styles or []:
        st_type = str(st.get("type", "")).lower()
        ent_type = style_map.get(st_type, st.get("type"))
        # Позиция — по целевой подстроке target (точно), иначе ручные offset/length
        target = st.get("target") or st.get("snippet")
        if target and target in text:
            off = text.find(target)
            ln = len(target)
        else:
            off = int(st.get("offset", 0))
            ln = int(st.get("length", len(text) - off))
        item = {
            "type": ent_type,
            "offset": off,
            "length": ln,
        }
        if "url" in st:
            item["url"] = st["url"]
            if ent_type == "MessageEntityTextUrl":
                item["isBolder"] = False
                item["isNoPreview"] = False
        if "language" in st or "lang" in st or ent_type == "MessageEntityCodeBlock":
            lang = st.get("language") or st.get("lang") or "undefined"
            snippet = text[off:off + ln]
            item["lang"] = lang
            item["lines"] = [line + "\n" for line in snippet.splitlines()]
        if ent_type in ["MessageUnorderedList", "MessageOrderedList"]:
            items_list = st.get("items") or text[off:off + ln].splitlines()
            curr_off = off
            list_arr = []
            for it_text in items_list:
                it_len = len(it_text) + (1 if not it_text.endswith("\n") else 0)
                list_arr.append({
                    "offset": curr_off,
                    "length": it_len,
                    "content": {"text": it_text.strip()}
                })
                curr_off += it_len
            item["list"] = list_arr
        entities.append(item)
    body = {"subject_hash": chat_hash, "content": _content(text, entities)}
    return _post("/message", body)


@mcp.tool()
def lenza_add_reaction(message_hash: str, emoji: str) -> dict:
    """Поставить реакцию (эмодзи) на сообщение."""
    return _post(f"/message/{message_hash}/reaction", {"name": emoji})


@mcp.tool()
def lenza_remove_reaction(message_hash: str, emoji: str) -> dict:
    """Убрать свою реакцию с сообщения."""
    # По спеку у DELETE нет тела: name передаётся query-параметром.
    return _request("DELETE", f"/message/{message_hash}/reaction",
                    params={"name": emoji})


@mcp.tool()
def lenza_create_thread(message_hash: str) -> dict:
    """Создать тред (ветку обсуждения) по сообщению. Возвращает hash треда."""
    return _post("/chat", {"type": "thread", "message_hash": message_hash})


@mcp.tool()
def lenza_reply_in_thread(message_hash: str, text: str,
                          send_to_chat: bool = False,
                          mentions: list = None) -> dict:
    """Ответить в треде: создаёт тред по сообщению (если его ещё нет) и пишет в него.
    send_to_chat=False (по умолчанию) — ответ только в треде; True — дублируется
    в ленту чата. mentions — как в lenza_send_message ({"user_hash","text"}).
    Возвращает hash треда и отправленного сообщения."""
    try:
        thread = _post("/chat", {"type": "thread", "message_hash": message_hash})
        thread_hash = thread.get("hash")
    except RuntimeError as e:
        if "thread is exists" not in str(e):
            raise
        # тред уже есть — берём его hash из родительского сообщения (из ленты)
        thread_hash = None
        info = _get(f"/chat/{message_hash}")
        if str(info.get("type", "")).lower() == "thread":
            thread_hash = message_hash
        if not thread_hash:
            raise RuntimeError(f"Не удалось определить hash существующего треда: {e}")
    text, entities = _mention_entities(thread_hash, text, mentions)
    body = {"subject_hash": thread_hash,
            "content": _content(text, entities or None)}
    if send_to_chat:
        body["send_to_chat"] = True
    msg = _post("/message", body)
    return {"thread_hash": thread_hash, "message": msg}


def _my_user_hash():
    """Hash собственного профиля (кэш). Нужен для senderIsMe в цитатах."""
    if not hasattr(_my_user_hash, "_cache"):
        prof = _get("/profile") or {}
        _my_user_hash._cache = prof.get("hash") or ""
    return _my_user_hash._cache


@mcp.tool()
def lenza_reply_message(chat_hash: str, message_hash: str, text: str) -> dict:
    """Ответить на сообщение (штатный quote-reply, кнопка «ответить»).
    Исходное сообщение цитируется над текстом ответа.
    chat_hash — чат, message_hash — сообщение, на которое отвечаем, text — ответ."""
    # читаем исходное из ленты чата (одиночный GET /message/{hash} отдаёт пустые поля)
    # /list возвращает ~60 сообщений; если источник не найден — цитата будет пустой
    src = None
    items = _get(f"/message/{chat_hash}/list")
    for m in (items if isinstance(items, list) else []):
        if isinstance(m, dict) and m.get("hash") == message_hash:
            src = m
            break
    src_text = _text(src) if src else ""
    src_user = (src.get("user") if src else {}) or {}
    if isinstance(src_user, list):
        src_user = src_user[0] if src_user else {}

    content = {
        "text": text,
        "entities": [
            {"type": "MessageParagraph", "offset": 0, "length": len(text)},
            {
                "type": "MessageReplyAsQuote",
                "length": 0, "offset": 0, "multiline": False,
                "senderIsMe": bool(src_user.get("hash"))
                              and src_user.get("hash") == _my_user_hash(),
                "message": src_text,
                "message_subject_hash": chat_hash,
                "message_user_username": src_user.get("nickname"),
                "message_hash": message_hash,
                "message_user_hash": src_user.get("hash"),
                "message_id": None,
            },
        ],
        "version": 2,
    }
    return _post("/message", {
        "subject_hash": chat_hash,
        "content": json.dumps(content, ensure_ascii=False),
    })


@mcp.tool()
def lenza_forward_message(message_hash: str, to_chat_hash: str) -> dict:
    """Переслать сообщение в другой чат."""
    return _post(f"/message/{message_hash}/forward/{to_chat_hash}", {})


@mcp.tool()
def lenza_mark_read(chat_hash: str) -> dict:
    """Пометить чат прочитанным."""
    return _post("/message/read", {"subject_hash": chat_hash})


@mcp.tool()
def lenza_read_mention(message_hash: str) -> dict:
    """Пометить упоминание прочитанным (снять бейдж '@' с чата).
    message_hash — сообщение с упоминанием. Обычный mark_read бейдж '@' не снимает."""
    return _request("PUT", f"/message/{message_hash}/read/mention")


@mcp.tool()
def lenza_edit_message(message_hash: str, new_text: str) -> dict:
    """Редактировать своё сообщение."""
    # content — в нативном JSON-формате, как при отправке (иначе plain-рендер)
    return _patch(f"/message/{message_hash}", {"content": _content(new_text)})


@mcp.tool()
def lenza_cancel_message(message_hash: str) -> dict:
    """Отменить (удалить) своё отправленное сообщение.
    Доступно создателю в течение 12 ч (админ/овнер чата — 72 ч)."""
    return _request("DELETE", f"/message/{message_hash}/cancel")


if __name__ == "__main__":
    mcp.run()
