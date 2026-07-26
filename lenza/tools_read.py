"""Инструменты чтения: чаты, сообщения, поиск, файлы, активность."""


from . import client, parsing
from .app import all_chats, mcp, profile, resolve_login

# Потолки limit по спеке API. Превышение даёт HTTP 400, поэтому режем на клиенте.
MAX_SEARCH = 50
MAX_SEARCH_IN_CHAT = 100
MAX_ACTIVITY = 100
MAX_ATTACHMENTS = 100
MAX_PAGE = 30

CHAT_KINDS = ("all", "private", "group", "channel", "bot")
ACTIVITY_TYPES = ("ALL", "MENTION", "THREAD", "REACTION", "APPLICATION")


def _slim_user(u):
    return {
        "hash": u.get("hash"),
        "nickname": u.get("nickname"),
        "login": u.get("login"),
        "domain": u.get("domain"),
    }


def _chat_kind(chat):
    return str(chat.get("type") or "").lower()


def _matches_kind(chat_type, kind):
    if kind == "all":
        return True
    if kind == "channel":
        return chat_type.startswith("channel")
    if kind == "bot":
        return chat_type.startswith("bot")
    return chat_type == kind


@mcp.tool()
def lenza_get_unread(only_mentions: bool = False, limit_per_chat: int = 3) -> list:
    """Непрочитанные сообщения по чатам, свежие сверху.

    only_mentions=False — все непрочитанные чаты. True — ИСКЛЮЧАЕТ личные (private),
    оставляя только группы/каналы (это НЕ фильтр по @-упоминаниям; для упоминаний
    используй lenza_get_activity(activity_type="MENTION")).
    Возвращает по limit_per_chat последних сообщений каждого чата.
    """
    unread = parsing.as_dicts(client.get("/message/unread"))
    if not unread:
        return []
    chats = {c.get("hash"): c for c in all_chats()}

    targets = []
    for item in unread:
        chat_hash = item.get("hash")
        if not chat_hash:
            continue
        chat = chats.get(chat_hash, {})
        chat_type = _chat_kind(chat)
        if only_mentions and chat_type == "private":
            continue
        targets.append((chat_hash, chat, chat_type, item))

    result = []
    for chat_hash, chat, chat_type, item in targets:
        try:
            items = client.get(f"/message/{chat_hash}/list")
        except client.LenzaAuthError:
            raise  # недействительный токен нельзя выдавать за «нет сообщений»
        except client.LenzaError as e:
            # часть чатов (bot_assistant, закрытая история) историю не отдаёт
            result.append({
                "chat_hash": chat_hash,
                "chat_title": chat.get("title") or item.get("title") or "(личный чат)",
                "type": chat_type or None,
                "messages": [],
                "error": str(e),
            })
            continue
        result.append({
            "chat_hash": chat_hash,
            "chat_title": chat.get("title") or item.get("title") or "(личный чат)",
            "type": chat_type or None,
            "messages": parsing.slim_messages(
                parsing.newest_first(items, limit_per_chat)),
        })
    return result


@mcp.tool()
def lenza_get_chats(kind: str = "all", limit: int = 100) -> list:
    """Список чатов. kind: all | private | group | channel | bot."""
    kind = (kind or "all").lower()
    if kind not in CHAT_KINDS:
        raise ValueError(f"kind должен быть одним из {', '.join(CHAT_KINDS)}")
    out = []
    for chat in all_chats():
        chat_type = _chat_kind(chat)
        if not _matches_kind(chat_type, kind):
            continue
        out.append({
            "hash": chat.get("hash"),
            "title": chat.get("title") or "(личный чат)",
            "type": chat_type or None,
            "hidden": bool(chat.get("hidden_at")),
        })
    return out[:limit] if limit else out


@mcp.tool()
def lenza_get_chat_info(chat_hash: str, include_users: bool = True) -> dict:
    """Информация о чате по hash + опционально список участников."""
    result = {"info": client.get(f"/chat/{chat_hash}")}
    if include_users:
        users = client.get(f"/chat/{chat_hash}/users")
        result["users"] = [_slim_user(u) for u in parsing.as_dicts(users)]
    return result


@mcp.tool()
def lenza_get_messages(chat_hash: str, limit: int = 20) -> list:
    """Последние сообщения чата (текст, автор, дата, вложения, реакции), свежие сверху.

    Эндпоинт /list отдаёт ленту вокруг первого непрочитанного либо 30 последних,
    поэтому реальный потолок — то, что вернул API (обычно ≤60). Для более
    глубокой прокрутки используй lenza_get_messages_page с якорем.
    """
    items = client.get(f"/message/{chat_hash}/list")
    return parsing.slim_messages(parsing.newest_first(items, limit))


@mcp.tool()
def lenza_search_messages(query: str, search_type: str = "MESSAGE",
                          chat_hash: str | None = None,
                          limit: int = 20) -> dict:
    """Поиск по тексту. search_type: MESSAGE|FILE|CONTACT|THREAD|ALL.
    chat_hash — ограничить конкретным чатом.

    limit режется до 50 (поиск по всем чатам) или 100 (поиск внутри чата):
    выше API отвечает ошибкой.
    """
    if chat_hash:
        params = {"s": query,
                  "limit": client.clamp(limit, 20, MAX_SEARCH_IN_CHAT)}
        data = client.get(f"/search/chat/{chat_hash}", params)
    else:
        params = {"s": query, "type": search_type,
                  "limit": client.clamp(limit, 20, MAX_SEARCH)}
        data = client.get("/search", params)

    if not isinstance(data, dict):
        return {"results": data}

    out = {}
    for key in ("messages", "messages_other", "files", "contacts", "threads"):
        val = data.get(key)
        if not val:
            continue
        if key in ("messages", "messages_other"):
            out[key] = parsing.slim_messages(val)
        elif key == "files":
            out[key] = [f for f in (parsing.slim_file(x)
                                    for x in parsing.as_dicts(val)) if f]
        elif key == "contacts":
            out[key] = [_slim_user(u) for u in parsing.as_dicts(val)]
        else:
            out[key] = val
    return out


@mcp.tool()
def lenza_get_user(login_or_hash: str) -> dict:
    """Профиль пользователя по login, login@domain или hash (uuid)."""
    path = resolve_login(login_or_hash)
    try:
        return client.get(path)
    except client.LenzaNotFound:
        # короткий логин мог быть из другого домена — пробуем как есть
        raw = (login_or_hash or "").strip()
        if "@" not in raw and not parsing.UUID_RE.match(raw):
            return client.get(f"/user/by-login/{raw}")
        raise


@mcp.tool()
def lenza_get_chat_users(chat_hash: str, search: str | None = None) -> list:
    """Участники чата. search — подстрока для фильтра по имени/логину."""
    params = {"s": search} if search else None
    users = client.get(f"/chat/{chat_hash}/users", params)
    return [_slim_user(u) for u in parsing.as_dicts(users)]


@mcp.tool()
def lenza_get_contacts() -> list:
    """Список контактов пользователя."""
    users = parsing.as_dicts(client.get("/user"))
    out = []
    for u in users:
        item = _slim_user(u)
        item["email"] = u.get("email")
        out.append(item)
    return out


@mcp.tool()
def lenza_get_attachments(chat_hash: str, limit: int = 50) -> list:
    """Файлы чата: имя, тип, размер, url, hash сообщения."""
    data = client.get(f"/chat/{chat_hash}/attachments",
                      {"limit": client.clamp(limit, 50, MAX_ATTACHMENTS)})
    files = [parsing.slim_file(f) for f in parsing.as_dicts(data)]
    return [f for f in files if f]


@mcp.tool()
def lenza_get_pinned_messages(chat_hash: str) -> list:
    """Закреплённые сообщения чата."""
    data = client.get(f"/message/chat/{chat_hash}/pin")
    return parsing.slim_messages(parsing.as_dicts(data))


@mcp.tool()
def lenza_get_notices() -> list:
    """Оповещения (ремайндеры) пользователя."""
    return parsing.as_list(client.get("/notice"))


@mcp.tool()
def lenza_get_unread_count() -> dict:
    """Счётчик непрочитанных сообщений профиля."""
    return client.get("/profile/count_unread") or {}


@mcp.tool()
def lenza_get_profile() -> dict:
    """Твой профиль (hash, login, nickname). Нужен чтобы отличать 'мои' упоминания."""
    return profile(force=True)


@mcp.tool()
def lenza_get_activity(activity_type: str = "ALL", unread: bool = False,
                       limit: int = 50) -> dict:
    """Панель активности: упоминания, треды, реакции, приложения.

    activity_type: ALL | MENTION | THREAD | REACTION | APPLICATION.
    unread=True — только непрочитанные. Точный источник 'где меня звали'.
    Возвращает {items: [...], counters: {...}}.
    """
    activity_type = (activity_type or "ALL").upper()
    if activity_type not in ACTIVITY_TYPES:
        raise ValueError(
            f"activity_type должен быть одним из {', '.join(ACTIVITY_TYPES)}")
    data = client.get("/activity", {
        "type": activity_type,
        "unread": str(bool(unread)).lower(),
        "limit": client.clamp(limit, 20, MAX_ACTIVITY),
    })
    counters = {}
    if isinstance(data, dict):
        counters = {k: v for k, v in data.items() if k not in ("items", "item")}
    return {"items": parsing.as_list(data), "counters": counters}


@mcp.tool()
def lenza_get_messages_page(message_hash: str, direction: str = "current",
                            limit: int = 15) -> list:
    """Листать историю вокруг сообщения. direction: prev | next | current.
    current = 15 назад + само + 15 вперёд. message_hash — якорь."""
    if direction not in ("prev", "next", "current"):
        direction = "current"
    data = client.get(f"/message/{message_hash}/{direction}",
                      {"limit": client.clamp(limit, 15, MAX_PAGE)})
    return parsing.slim_messages(parsing.as_dicts(data))


@mcp.tool()
def lenza_count_messages(chat_hash: str, from_ts: int, to_ts: int) -> dict:
    """Количество сообщений в чате за период.
    from_ts/to_ts — Unix-время в СЕКУНДАХ (10 знаков). ВНИМАНИЕ: поле date в
    выдаче других инструментов — ISO-строка, а сырое время API — в микросекундах;
    сюда передавай именно секунды, иначе промах."""
    return client.get("/message/count/from_to", {
        "subject_hash": chat_hash, "from": from_ts, "to": to_ts,
    }) or {}


@mcp.tool()
def lenza_get_last_messages_multi(chat_hashes: list[str]) -> list:
    """Последние сообщения сразу по нескольким чатам (батч).
    chat_hashes — список hash чатов. Для саммари 'по всем каналам'."""
    if not chat_hashes:
        return []
    params = [("hash", h) for h in chat_hashes]
    return parsing.as_list(client.request("GET", "/chat/last_messages",
                                         params=params))


@mcp.tool()
def lenza_get_common_chats(user_hash: str) -> list:
    """Общие чаты с пользователем — 'с кем обсуждали' по конкретному человеку."""
    return parsing.as_list(client.get(f"/user/{user_hash}/chat/together"))


@mcp.tool()
def lenza_get_online_status(user_hashes: list[str]) -> dict:
    """Дата последнего онлайна пользователей (батч по списку hash)."""
    if not user_hashes:
        return {}
    params = [("hash", h) for h in user_hashes]
    return client.request("GET", "/user/online/last", params=params) or {}


@mcp.tool()
def lenza_get_who_read(message_hash: str) -> list:
    """Кто прочитал сообщение."""
    return parsing.as_list(client.get(f"/message/{message_hash}/who_read"))


@mcp.tool()
def lenza_get_chat_links(chat_hash: str, search: str | None = None) -> list:
    """Ссылки, которыми делились в чате. search — подстрока."""
    params = {"s": search} if search else None
    return parsing.as_list(client.get(f"/chat/{chat_hash}/links", params))
