"""Инструменты для файлов: загрузка, отправка вложением, скачивание.

Загрузка в Lenza двухшаговая: сначала `GET /file/server/upload` выдаёт
одноразовый URL файлового сервера, затем файл уходит туда обычным
multipart-запросом БЕЗ авторизации. Ответ содержит id, который и
прикрепляется к сообщению.
"""

import os

import requests

from . import client
from .app import mcp
from .tools_write import lenza_send_message

# Тип сервера загрузки. Для вложений в сообщения — MESSAGE_FILE.
UPLOAD_SERVER = "MESSAGE_FILE"
# Ссылка одноразовая и живёт минуты, поэтому берётся прямо перед отправкой.
UPLOAD_TIMEOUT = 300


def _upload(path):
    """Файл с диска -> метаданные загруженного вложения."""
    if not os.path.isfile(path):
        raise client.LenzaError(f"Файл не найден: {path}")

    size = os.path.getsize(path)
    slot = client.get("/file/server/upload", {"server": UPLOAD_SERVER})
    if not isinstance(slot, dict) or not slot.get("url"):
        raise client.LenzaError("Файловый сервер не выдал ссылку для загрузки")

    limit = slot.get("limit_size")
    if isinstance(limit, int) and size > limit:
        raise client.LenzaError(
            f"Файл {size} байт превышает предел сервера {limit} байт")

    with open(path, "rb") as fh:
        resp = requests.post(slot["url"], timeout=UPLOAD_TIMEOUT,
                             files={"file": (os.path.basename(path), fh)})
    return _upload_result(resp, path)


def _upload_result(resp, path):
    try:
        body = resp.json()
    except ValueError:
        raise client.LenzaError(
            f"Файловый сервер ответил не-JSON (HTTP {resp.status_code}) "
            f"при загрузке {os.path.basename(path)}") from None

    info = body.get("response", body) if isinstance(body, dict) else body
    if resp.status_code != 200 or not isinstance(info, dict) or not info.get("id"):
        code = (body.get("errCode") or body.get("error")
                if isinstance(body, dict) else None)
        raise client.LenzaError(
            f"Загрузка не удалась (HTTP {resp.status_code}"
            f"{f', {code}' if code else ''}): {str(body)[:200]}")
    return info


@mcp.tool()
def lenza_upload_file(file_path: str) -> dict:
    """Загрузить файл с диска в хранилище Lenza, без отправки в чат.

    Возвращает id вложения — его можно передать в attachment_hashes у
    lenza_send_message. Если файл нужно просто отправить, используй
    lenza_send_file: он делает оба шага сразу.
    """
    info = _upload(file_path)
    return {
        "attachment_id": info.get("id"),
        "name": info.get("name"),
        "size": info.get("size"),
        "type": info.get("type"),
        "mime": info.get("mime_type"),
        "url": info.get("url"),
    }


@mcp.tool()
def lenza_send_file(chat_hash: str, file_path: str, text: str = "") -> dict:
    """Отправить файл с диска в чат одним вызовом.

    text — необязательная подпись к файлу. Поддерживает несколько файлов,
    если передать пути через `|` (вертикальную черту).
    """
    paths = [p.strip() for p in file_path.split("|") if p.strip()]
    if not paths:
        raise client.LenzaError("Не указан путь к файлу")

    uploaded = [_upload(p) for p in paths]
    result = lenza_send_message(chat_hash, text,
                               attachment_hashes=[u["id"] for u in uploaded])
    result["attachments"] = [{"name": u.get("name"), "size": u.get("size")}
                             for u in uploaded]
    return result


@mcp.tool()
def lenza_download_file(url: str, save_path: str) -> dict:
    """Скачать файл из чата на диск.

    url — ссылка из поля attachments сообщения (см. lenza_get_messages или
    lenza_get_attachments). save_path — куда сохранить: путь к файлу или
    существующая папка, тогда имя берётся из ссылки.
    """
    if not str(url).startswith("https://"):
        raise client.LenzaError(f"Ожидается https-ссылка, получено: {url!r}")

    target = save_path
    if os.path.isdir(save_path):
        name = os.path.basename(url.split("?")[0]) or "lenza-file"
        target = os.path.join(save_path, name)

    parent = os.path.dirname(os.path.abspath(target))
    if not os.path.isdir(parent):
        raise client.LenzaError(f"Папка не существует: {parent}")

    # файлы отдаются по прямой ссылке хранилища, токен не нужен
    with requests.get(url, timeout=UPLOAD_TIMEOUT, stream=True) as resp:
        if resp.status_code != 200:
            raise client.LenzaError(
                f"Скачивание не удалось (HTTP {resp.status_code}): {url}")
        written = 0
        with open(target, "wb") as fh:
            for chunk in resp.iter_content(chunk_size=64 * 1024):
                fh.write(chunk)
                written += len(chunk)

    return {"saved_to": os.path.abspath(target), "size": written}
