"""Инструменты работы с тредами: папка «Треды», непрочитанные, подписка."""

from . import client, parsing
from .app import mcp

THREAD_FILTERS = ("unread", "mentions")
MAX_THREADS = 100


@mcp.tool()
def lenza_get_threads(subject_hash: str | None = None,
                      filter_by: str | None = None,
                      with_archived: bool = False,
                      limit: int = 20, offset: int = 0) -> list:
    """Список тредов пользователя (папка «Треды»).

    subject_hash — ограничить одним родительским чатом.
    filter_by: 'unread' (с непрочитанным) или 'mentions' (с упоминаниями).
    with_archived=True — включать скрытые и архивные треды.
    """
    params = {
        "limit": client.clamp(limit, 20, MAX_THREADS),
        "offset": max(0, int(offset)),
    }
    if subject_hash:
        params["subject_hash"] = subject_hash
    if filter_by:
        fb = filter_by.lower()
        if fb not in THREAD_FILTERS:
            raise client.LenzaError(
                f"filter_by {filter_by!r} неизвестен, ожидается: "
                f"{', '.join(THREAD_FILTERS)}")
        params["filter"] = fb
    if with_archived:
        params["with_archived"] = "true"
    return parsing.as_dicts(client.get("/threads", params))


@mcp.tool()
def lenza_get_unread_threads(subject_hash: str | None = None,
                             thread_hash: str | None = None) -> dict:
    """Непрочитанные треды пользователя и агрегированные счётчики."""
    params = {}
    if subject_hash:
        params["subject_hash"] = subject_hash
    if thread_hash:
        params["thread_hash"] = thread_hash
    data = client.get("/threads/unread", params or None)
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_get_chat_threads(chat_hash: str, search: str | None = None,
                           limit: int = 100, offset: int = 0) -> list:
    """Список тредов конкретного чата. search — подстрока поиска."""
    params = {
        "limit": client.clamp(limit, 100, MAX_THREADS),
        "offset": max(0, int(offset)),
    }
    if search:
        params["s"] = search
    return parsing.as_dicts(client.get(f"/chat/{chat_hash}/threads", params))


@mcp.tool()
def lenza_get_thread(thread_hash: str) -> dict:
    """Карточка треда (ThreadMetadata): родитель, настройки, счётчики."""
    data = client.get(f"/thread/{thread_hash}")
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_subscribe_thread(thread_hash: str, subscribe: bool = True) -> dict:
    """Подписаться на уведомления треда или отписаться (subscribe=False)."""
    if subscribe:
        client.put(f"/chat/{thread_hash}/subscribe")
    else:
        client.delete(f"/chat/{thread_hash}/unsubscribe")
    return {"thread_hash": thread_hash, "subscribed": subscribe}
