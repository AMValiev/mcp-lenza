"""Опросы в сообщениях: создание, получение, голосование, закрытие, ответы."""

import json

from . import client, parsing
from .app import mcp

POLL_TYPES = ("regular", "quiz")
MAX_POLL_VOTERS = 50


@mcp.tool()
def lenza_create_poll(chat_hash: str, question: str, options: list[str],
                      description: str = "", poll_type: str = "regular",
                      is_anonymous: bool = True, allow_multiple: bool = False,
                      allow_add_options: bool = False,
                      allow_revote: bool = True) -> dict:
    """Создать опрос в чате (сообщение типа POLL).

    question — вопрос (до 255 символов); options — 2–12 вариантов ответа.
    poll_type: 'regular' (обычный) или 'quiz' (викторина).
    """
    q = (question or "").strip()
    if not q:
        raise client.LenzaError("Вопрос опроса не может быть пустым")
    if len(q) > 255:
        raise client.LenzaError("Вопрос опроса не может быть длиннее 255 символов")

    clean_opts = [str(o).strip() for o in (options or []) if str(o).strip()]
    if not (2 <= len(clean_opts) <= 12):
        raise client.LenzaError("В опросе должно быть от 2 до 12 вариантов ответа")

    pt = (poll_type or "regular").lower()
    if pt not in POLL_TYPES:
        raise client.LenzaError(
            f"poll_type {poll_type!r} неизвестен, ожидается: "
            f"{', '.join(POLL_TYPES)}")

    poll_obj = {
        "question": q,
        "options": clean_opts,
        "type": pt,
        "is_anonymous": bool(is_anonymous),
        "allow_multiple": bool(allow_multiple),
        "allow_add_options": bool(allow_add_options),
        "allow_revote": bool(allow_revote),
    }
    if description:
        poll_obj["description"] = description

    return client.post("/message", {
        "subject_hash": chat_hash,
        "poll": json.dumps(poll_obj, ensure_ascii=False),
    })


@mcp.tool()
def lenza_get_poll(message_hash: str, compact_voters: bool = False) -> dict:
    """Получить состояние опроса и варианты ответов по hash сообщения."""
    params = {"compact_voters": "true"} if compact_voters else None
    data = client.get(f"/message/{message_hash}/poll", params)
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_vote_poll(message_hash: str, option_ids: list[str],
                    compact_voters: bool = False) -> dict:
    """Проголосовать в опросе (пустой option_ids снимает голос при allow_revote)."""
    params = {"compact_voters": "true"} if compact_voters else None
    data = client.request(
        "POST",
        f"/message/{message_hash}/poll/vote",
        params=params,
        json_body={"option_ids": list(option_ids)},
    )
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_close_poll(message_hash: str, compact_voters: bool = False) -> dict:
    """Закрыть опрос — голосование больше не принимается."""
    params = {"compact_voters": "true"} if compact_voters else None
    data = client.request("POST", f"/message/{message_hash}/poll/close", params=params)
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_get_poll_voters(message_hash: str, option_id: str,
                          limit: int = 50, offset: int = 0) -> list:
    """Кто проголосовал за конкретный вариант открытого опроса."""
    params = {
        "limit": client.clamp(limit, 50, MAX_POLL_VOTERS),
        "offset": max(0, int(offset)),
    }
    data = client.get(
        f"/message/{message_hash}/poll/options/{option_id}/voters",
        params,
    )
    return parsing.as_dicts(data)
