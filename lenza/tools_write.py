"""Инструменты записи: сообщения, реакции, треды, ответы, отметки о прочтении."""

import json

from . import client, parsing
from .app import mcp, my_user_hash

# Соответствие человекочитаемых имён стилей типам entity Lenza
STYLE_MAP = {
    "bold": parsing.BOLD,
    "italic": parsing.ITALIC,
    "underline": parsing.UNDERLINE,
    "strikethrough": parsing.STRIKE,
    "strike": parsing.STRIKE,
    "code": parsing.CODE,
    "code_block": parsing.CODE_BLOCK,
    "quote": parsing.QUOTE,
    "h1": parsing.HEADER,
    "header": parsing.HEADER,
    "link": parsing.LINK,
    "unordered_list": parsing.UNORDERED_LIST,
    "bullet_list": parsing.UNORDERED_LIST,
    "ordered_list": parsing.ORDERED_LIST,
    "numbered_list": parsing.ORDERED_LIST,
}


def get_message(message_hash):
    """Одно сообщение по hash. API отдаёт его в обёртке `item`."""
    data = client.get(f"/message/{message_hash}")
    if isinstance(data, dict):
        item = data.get("item")
        if isinstance(item, dict):
            return item
        if data.get("hash"):
            return data
    return {}


def _send(chat_hash, content, extra=None):
    body = {"subject_hash": chat_hash, "content": content}
    if extra:
        body.update(extra)
    return client.post("/message", body)


PRIORITIES = ("normal", "low", "critical")


@mcp.tool()
def lenza_send_message(chat_hash: str, text: str,
                       attachment_hashes: list[str] | None = None,
                       mentions: list[dict] | str | None = None,
                       priority: str | None = None,
                       tag_names: list[str] | None = None,
                       spoilers: list[str] | None = None,
                       preserve_draft: bool = False) -> dict:
    """Отправить сообщение в чат с разметкой HTML или Markdown.

    HTML: <b>жирный</b>, <i>курсив</i>, <u>подчёркнутый</u>, <s>зачёркнутый</s>,
    <code>код</code>, <pre>блок</pre>, <h1>заголовок</h1>, <blockquote>цитата</blockquote>.
    Markdown: **жирный**, *курсив*, ~~зачёркнутый~~, `код`, ```блок```,
    # заголовок, > цитата, [текст](https://url).
    Незнакомые угловые скобки (List<String>) остаются текстом как есть.

    Голые URL становятся кликабельными сами — оборачивать не нужно.

    mentions — [{"user_hash": "<uuid>"|"all", "text": "@Имя"}]; метка ищется
    в тексте, при отсутствии дописывается в конец. Метка должна совпадать с
    текстом ЦЕЛИКОМ: при "@Арсен" в слове «@Арсена» хвост останется вне
    упоминания. Принимается и JSON-строкой.

    priority: normal | low (без звука) | critical (пробивает DND).
    tag_names — имена тегов без «#»; spoilers — UUID вложений под спойлер.
    preserve_draft — сохранить текущий черновик чата после отправки.
    """
    clean, content = parsing.build_content(chat_hash, text, mentions)
    extra = {}
    if attachment_hashes:
        extra["attachments"] = attachment_hashes
    if priority:
        prio = priority.lower()
        if prio not in PRIORITIES:
            raise client.LenzaError(
                f"priority {priority!r} неизвестен, ожидается: "
                f"{', '.join(PRIORITIES)}")
        extra["priority"] = prio
    if tag_names:
        extra["tag_names"] = tag_names
    if spoilers:
        extra["spoilers"] = spoilers
    if preserve_draft:
        extra["preserve_draft"] = True
    return _send(chat_hash, content, extra or None)


def _style_entity(text, style, cursor):
    """Одна entity из описания стиля. cursor — позиции повторных target."""
    st_type = str(style.get("type", "")).lower()
    ent_type = STYLE_MAP.get(st_type, style.get("type"))
    target = style.get("target") or style.get("snippet")
    if target:
        start = text.find(target, cursor.get(target, 0))
        if start < 0:
            start = int(style.get("offset", 0))
            length = int(style.get("length", len(text) - start))
        else:
            length = len(target)
            cursor[target] = start + length
    else:
        start = int(style.get("offset", 0))
        length = int(style.get("length", len(text) - start))

    item = {"type": ent_type, "offset": start, "length": length}
    if "url" in style:
        item["url"] = style["url"]
        if ent_type == parsing.LINK:
            item["isBolder"] = False
            item["isNoPreview"] = False
    if ent_type == parsing.CODE_BLOCK or "language" in style or "lang" in style:
        snippet = text[start:start + length]
        item["lang"] = style.get("language") or style.get("lang") or "undefined"
        item["lines"] = [line + "\n" for line in snippet.splitlines()] or ["\n"]
    if ent_type in (parsing.UNORDERED_LIST, parsing.ORDERED_LIST):
        item["list"] = _list_items(style, text, start, length)
    return item


def _list_items(style, text, start, length):
    entries = style.get("items") or text[start:start + length].splitlines()
    out = []
    offset = start
    for entry in entries:
        span = len(entry) + (0 if entry.endswith("\n") else 1)
        out.append({"offset": offset, "length": span,
                    "content": {"text": entry.strip()}})
        offset += span
    return out


@mcp.tool()
def lenza_send_formatted_message(chat_hash: str, text: str,
                                 styles: list[dict] | str | None = None,
                                 mentions: list[dict] | str | None = None) -> dict:
    """Отправить сообщение с точным управлением форматированием.

    Текст берётся как есть, разметка НЕ парсится — позиции задаёшь сам.
    Для обычной разметки проще lenza_send_message.

    styles — [{"type": "bold"|"italic"|"underline"|"strikethrough"|"code"|
      "code_block"|"quote"|"h1"|"link"|"unordered_list"|"ordered_list",
      "target": "подстрока", "url": "https://...", "language": "sql",
      "items": ["пункт 1", "пункт 2"]}]
    Позицию задавай через "target" — offset и length вычисляются сами,
    повторные вхождения одной подстроки берутся по порядку. Ручные
    "offset"/"length" — если target не найден.
    styles и mentions принимаются и JSON-строкой.
    """
    # Экранирование делает content_json; здесь текст чистый, чтобы target
    # и offset считались по тем же символам, что видит клиент Lenza.
    text, entities = parsing.mention_entities(chat_hash, text, mentions)
    cursor = {}
    for style in parsing.normalize_dict_list(styles):
        entities.append(_style_entity(text, style, cursor))
    return _send(chat_hash, parsing.content_json(text, entities))


@mcp.tool()
def lenza_add_reaction(message_hash: str, emoji: str) -> dict:
    """Поставить реакцию (эмодзи) на сообщение."""
    return client.post(f"/message/{message_hash}/reaction", {"name": emoji})


@mcp.tool()
def lenza_remove_reaction(message_hash: str, emoji: str) -> dict:
    """Убрать свою реакцию с сообщения."""
    # По спеке у DELETE нет тела: name передаётся query-параметром.
    return client.delete(f"/message/{message_hash}/reaction", {"name": emoji})


@mcp.tool()
def lenza_create_thread(message_hash: str) -> dict:
    """Создать тред (ветку обсуждения) по сообщению. Возвращает hash треда."""
    return client.post("/chat", {"type": "thread",
                                "message_hash": message_hash})


def _thread_hash(message_hash):
    """Hash треда сообщения: создаёт тред либо находит существующий."""
    try:
        thread = client.post("/chat", {"type": "thread",
                                       "message_hash": message_hash})
        if isinstance(thread, dict) and thread.get("hash"):
            return thread["hash"]
        raise client.LenzaError(f"Тред создан без hash: {thread}")
    except client.LenzaError as e:
        if "thread is exists" not in str(e):
            raise
    # Тред уже есть — надёжный путь: поле thread родительского сообщения
    src = get_message(message_hash)
    thread = src.get("thread")
    if isinstance(thread, dict) and thread.get("hash"):
        return thread["hash"]
    info = client.get(f"/chat/{message_hash}")
    if isinstance(info, dict) and str(info.get("type", "")).lower() == "thread":
        return message_hash
    raise client.LenzaError(
        f"Тред для сообщения {message_hash} существует, но его hash не определён")


@mcp.tool()
def lenza_reply_in_thread(message_hash: str, text: str,
                          send_to_chat: bool = False,
                          mentions: list[dict] | str | None = None) -> dict:
    """Ответить в треде: создаёт тред по сообщению (если его ещё нет) и пишет в него.

    send_to_chat=False (по умолчанию) — ответ только в треде; True — дублируется
    в ленту чата. mentions — как в lenza_send_message.
    Возвращает hash треда и отправленного сообщения.
    """
    thread_hash = _thread_hash(message_hash)
    clean, content = parsing.build_content(thread_hash, text, mentions)
    extra = {"send_to_chat": True} if send_to_chat else None
    msg = _send(thread_hash, content, extra)
    return {"thread_hash": thread_hash, "message": msg}


@mcp.tool()
def lenza_reply_message(chat_hash: str, message_hash: str, text: str) -> dict:
    """Ответить на сообщение (штатный quote-reply, кнопка «ответить»).

    Исходное сообщение цитируется над текстом ответа. Работает с сообщением
    любой давности: оно читается напрямую по hash, а не ищется в ленте чата.
    """
    src = get_message(message_hash)
    if not src:
        raise client.LenzaError(
            f"Сообщение {message_hash} не найдено — цитата была бы пустой")

    src_user = src.get("user") or {}
    if isinstance(src_user, list):
        src_user = src_user[0] if src_user else {}
    src_hash = src_user.get("hash") if isinstance(src_user, dict) else None

    content = {
        "text": text,
        "entities": [
            {"type": parsing.PARAGRAPH, "offset": 0,
             "length": parsing.u16_len(text)},
            {
                "type": "MessageReplyAsQuote",
                "length": 0, "offset": 0, "multiline": False,
                "senderIsMe": bool(src_hash) and src_hash == my_user_hash(),
                "message": parsing.message_text(src),
                "message_subject_hash": src.get("subject_hash") or chat_hash,
                "message_user_username": src_user.get("nickname")
                                         if isinstance(src_user, dict) else None,
                "message_hash": message_hash,
                "message_user_hash": src_hash,
                "message_id": None,
            },
        ],
        "version": 2,
    }
    return _send(chat_hash, json.dumps(content, ensure_ascii=False))


@mcp.tool()
def lenza_forward_message(message_hash: str, to_chat_hash: str) -> dict:
    """Переслать сообщение в другой чат."""
    return client.post(f"/message/{message_hash}/forward/{to_chat_hash}")


@mcp.tool()
def lenza_mark_read(chat_hash: str) -> dict:
    """Пометить чат прочитанным."""
    return client.post("/message/read", {"subject_hash": chat_hash})


@mcp.tool()
def lenza_read_mention(message_hash: str) -> dict:
    """Пометить упоминание прочитанным (снять бейдж '@' с чата).
    message_hash — сообщение с упоминанием. Обычный mark_read бейдж '@' не снимает."""
    return client.put(f"/message/{message_hash}/read/mention")


@mcp.tool()
def lenza_edit_message(message_hash: str, new_text: str,
                       tag_names: list[str] | None = None,
                       spoilers: list[str] | None = None) -> dict:
    """Редактировать своё сообщение. Разметка как в lenza_send_message.

    tag_names — новый список тегов сообщения без «#» (полная замена);
    spoilers — UUID вложений, скрываемых спойлером.
    """
    clean, entities = parsing.parse_markup(new_text)
    body = {"content": parsing.content_json(clean, entities)}
    if tag_names is not None:
        body["tag_names"] = tag_names
    if spoilers:
        body["spoilers"] = spoilers
    return client.patch(f"/message/{message_hash}", body)


@mcp.tool()
def lenza_cancel_message(message_hash: str) -> dict:
    """Отменить (удалить) своё отправленное сообщение.
    Доступно создателю в течение 12 ч (админ/овнер чата — 72 ч)."""
    return client.delete(f"/message/{message_hash}/cancel")
