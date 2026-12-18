"""Инструменты по отдельным сообщениям: закрепление, отложенная отправка,
реакции по эмодзи, история правок.

Часть ручек ведёт себя не так, как ждёшь по названию, и это закреплено в
подсказках инструментов: списка всех реакций у API нет (только выборка по
конкретному эмодзи), а сохранённых сообщений («закладок») нет вовсе.
"""

from . import client, parsing
from .app import mcp
from .tools_write import get_message

MAX_SCHEDULED = 100


@mcp.tool()
def lenza_get_message(message_hash: str) -> dict:
    """Одно сообщение по hash: текст, автор, дата, вложения, реакции, тред."""
    return parsing.slim_message(get_message(message_hash))


@mcp.tool()
def lenza_pin_message(message_hash: str) -> dict:
    """Закрепить сообщение в чате.

    Закреп виден всем участникам. Снять — lenza_unpin_message.
    """
    client.post(f"/message/{message_hash}/pin")
    return {"pinned": True, "message_hash": message_hash}


@mcp.tool()
def lenza_unpin_message(message_hash: str) -> dict:
    """Снять закрепление сообщения. Действует на всех участников чата."""
    client.delete(f"/message/{message_hash}/pin")
    return {"pinned": False, "message_hash": message_hash}


@mcp.tool()
def lenza_get_reactions(message_hash: str) -> list:
    """Кто и чем отреагировал на сообщение.

    Отдельной ручки «все реакции» у API нет: эмодзи берутся из самого
    сообщения, затем по каждому запрашивается список людей.
    """
    message = get_message(message_hash)
    reactions = message.get("reactions")
    if not isinstance(reactions, dict) or not reactions:
        return []

    out = []
    for emoji in reactions:
        try:
            data = client.get(f"/message/{message_hash}/reaction",
                              {"name": emoji})
        except client.LenzaError:
            # реакцию могли снять между двумя запросами
            continue
        users = [{"name": u.get("nickname") or u.get("login"),
                  "user_hash": u.get("hash"),
                  "at": parsing.ts_to_iso(u.get("created_at"))}
                 for u in parsing.as_dicts(data)]
        out.append({"emoji": emoji, "count": len(users), "users": users})
    return out


@mcp.tool()
def lenza_get_message_history(message_hash: str) -> list:
    """История правок сообщения: как текст выглядел до каждого изменения.

    Порядок хронологический, первая запись — исходный текст. Пустой список —
    сообщение не редактировали.
    """
    data = client.get(f"/message/{message_hash}/history")
    # Порядок берётся как отдал API (от старых к новым). Сортировать по
    # времени нельзя: created_at с точностью до секунды, и правки, сделанные
    # внутри одной секунды, получают одинаковую метку — сортировка их путает.
    return [{
        "at": parsing.ts_to_iso(v.get("created_at")),
        "text": parsing.message_text(v),
    } for v in parsing.as_dicts(data)]


@mcp.tool()
def lenza_schedule_message(chat_hash: str, text: str,
                           send_at: int | None = None,
                           send_type: str = "TIME",
                           spoilers: list[str] | None = None) -> dict:
    """Отложить отправку сообщения.

    send_type: TIME (по времени send_at, по умолчанию) или ONLINE (когда
    собеседник появится в сети). send_at — Unix-время в СЕКУНДАХ.
    Список отложенных — lenza_get_scheduled, отмена — lenza_cancel_scheduled.
    """
    st = (send_type or "TIME").upper()
    if st not in ("TIME", "ONLINE"):
        raise client.LenzaError(
            f"send_type {send_type!r} неизвестен, ожидается: TIME, ONLINE")
    if st == "TIME" and send_at is None:
        raise client.LenzaError("При send_type='TIME' обязателен send_at")

    _, content = parsing.build_content(chat_hash, text, None)
    body = {"subject_hash": chat_hash, "message": content}
    if send_at is not None:
        body["send_at"] = int(send_at)
    if st != "TIME":
        body["send_type"] = st
    if spoilers:
        body["spoilers"] = spoilers

    data = client.post("/message/scheduled", body)
    result = data if isinstance(data, dict) else {}
    return {
        # отложенное идентифицируется полем id, поля hash у него нет
        "scheduled_hash": result.get("id"),
        "send_at": parsing.ts_to_iso(result.get("send_at") or send_at),
        "chat_hash": chat_hash,
        "text": parsing.message_text(result),
    }


@mcp.tool()
def lenza_get_scheduled(chat_hash: str | None = None,
                        limit: int = 50) -> list:
    """Отложенные сообщения, ещё не отправленные.

    chat_hash — ограничить одним чатом, иначе по всем.
    """
    params = {"limit": client.clamp(limit, 50, MAX_SCHEDULED)}
    if chat_hash:
        params["subject_hash"] = chat_hash

    data = client.get("/message/scheduled", params)
    out = [{
        # id, а не hash: его же передавать в lenza_cancel_scheduled
        "scheduled_hash": item.get("id"),
        "chat_hash": item.get("subject_hash"),
        "text": parsing.message_text(item),
        "send_at": parsing.ts_to_iso(item.get("send_at")),
        "created": parsing.ts_to_iso(item.get("created_at")),
        "attachments": len(parsing.as_dicts(item.get("attachments"))),
    } for item in parsing.as_dicts(data)]
    out.sort(key=lambda x: x["send_at"] or "")
    return out


@mcp.tool()
def lenza_cancel_scheduled(scheduled_hash: str) -> dict:
    """Отменить отложенное сообщение — оно не будет отправлено.

    scheduled_hash — hash из lenza_get_scheduled, не hash обычного сообщения.
    """
    client.delete(f"/message/scheduled/{scheduled_hash}")
    return {"cancelled": True, "scheduled_hash": scheduled_hash}


@mcp.tool()
def lenza_get_drafts() -> list:
    """Черновики: незаконченные сообщения по чатам."""
    items = parsing.as_dicts(client.get("/chat/draft"))
    return [{
        "chat_hash": d.get("subject_hash") or d.get("hash"),
        "text": parsing.message_text(d) or d.get("draft"),
        "updated": parsing.ts_to_iso(parsing.raw_ts(d)),
    } for d in items]
