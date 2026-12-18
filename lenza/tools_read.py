"""Инструменты чтения: чаты, сообщения, поиск, файлы, активность."""


from . import client, parsing
from .app import all_chats, mcp, profile, resolve_login, user_names

# Потолки limit по спеке API. Превышение даёт HTTP 400, поэтому режем на клиенте.
MAX_SEARCH = 50
MAX_SEARCH_IN_CHAT = 100
MAX_ACTIVITY = 100
MAX_ATTACHMENTS = 100
MAX_PAGE = 30
# Потолок выборки истории: страницы склеиваются пагинатором. Ограничение
# нужно, чтобы случайный limit=100000 не выгребал чат сотнями запросов.
MAX_HISTORY = 500

CHAT_KINDS = ("all", "private", "group", "channel", "bot")
ACTIVITY_TYPES = ("ALL", "MENTION", "THREAD", "REACTION", "APPLICATION")


def _slim_user(u):
    # ключ name, а не nickname: во всех остальных выдачах человек назван так
    return {
        "hash": u.get("hash"),
        "name": u.get("nickname") or u.get("login"),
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
    limit_per_chat=1 — быстрый обзор без запросов к истории: подходит, когда
    нужно понять «где непрочитанное», а не читать переписку.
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

    if limit_per_chat <= 1:
        return _unread_preview(targets)

    result = []
    for chat_hash, chat, chat_type, item in targets:
        try:
            # ровно нужное число вместо ленты ~60 сообщений: payload на порядок меньше
            items = client.paginate_messages(chat_hash, limit_per_chat)
        except client.LenzaAuthError:
            raise  # недействительный токен нельзя выдавать за «нет сообщений»
        except client.LenzaError as e:
            # часть чатов (bot_assistant, закрытая история) историю не отдаёт
            result.append({**_chat_head(chat_hash, chat, chat_type, item),
                           "messages": [], "error": str(e)})
            continue
        result.append({**_chat_head(chat_hash, chat, chat_type, item),
                       "messages": parsing.slim_messages(items)})
    return result


def _chat_head(chat_hash, chat, chat_type, item):
    return {
        "chat_hash": chat_hash,
        "chat_title": chat.get("title") or item.get("title") or "(личный чат)",
        "type": chat_type or None,
    }


def _unread_preview(targets):
    """Одно последнее сообщение на чат — без запроса на каждый чат.

    Список чатов уже содержит последнее сообщение и всё равно кэшируется,
    поэтому обзор непрочитанного обходится без обращений к истории: раньше
    это стоило по запросу на каждый чат (~0.15 с каждый).

    Сообщение здесь облегчённое: вместо объекта `user` только `user_hash`,
    поэтому имя автора восстанавливается через кэш имён.
    """
    authors = {chat.get("message", {}).get("user_hash")
               for _, chat, _, _ in targets
               if isinstance(chat.get("message"), dict)}
    names = user_names(authors)

    result = []
    for chat_hash, chat, chat_type, item in targets:
        head = _chat_head(chat_hash, chat, chat_type, item)
        last = chat.get("message")
        if not isinstance(last, dict):
            result.append({**head, "messages": []})
            continue
        slim = parsing.slim_messages([last])
        if slim:
            slim[0]["author"] = names.get(last.get("user_hash"))
            slim[0]["author_hash"] = last.get("user_hash")
        result.append({**head, "messages": slim})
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
def lenza_get_messages(chat_hash: str, limit: int = 20,
                       before_ts: int | None = None) -> list:
    """Сообщения чата: текст, автор, дата, вложения, реакции, тред. Свежие сверху.

    limit не ограничен потолком страницы — сервер листается сам, так что
    можно запросить и 500 сообщений. Глубина ограничена только историей чата.

    before_ts — Unix-время в СЕКУНДАХ: вернуть только сообщения раньше этой
    метки. Для продолжения выборки возьми поле date последнего полученного
    сообщения и переведи в секунды. Без него — с самых свежих.
    """
    want = client.clamp(limit, 20, MAX_HISTORY)
    items = client.paginate_messages(chat_hash, want, before_ts=before_ts)
    return parsing.slim_messages(parsing.newest_first(items, want))


@mcp.tool()
def lenza_search_messages(query: str, search_type: str = "MESSAGE",
                          chat_hash: str | None = None,
                          limit: int = 20,
                          search_by_thread: bool | None = None) -> dict:
    """Поиск по тексту. search_type: MESSAGE|FILE|CONTACT|THREAD|ALL.
    chat_hash — ограничить конкретным чатом.
    search_by_thread — учитывать ли треды при поиске внутри чата.

    Для глобального поиска (без chat_hash) API требует минимум 3 символа.
    limit режется до 50 (поиск по всем чатам) или 100 (поиск внутри чата):
    выше API отвечает ошибкой.
    """
    if chat_hash:
        params = {"s": query,
                  "limit": client.clamp(limit, 20, MAX_SEARCH_IN_CHAT)}
        if search_by_thread is not None:
            params["searchByThread"] = str(bool(search_by_thread)).lower()
        data = client.get(f"/search/chat/{chat_hash}", params)
    else:
        if len((query or "").strip()) < 3:
            raise client.LenzaError(
                "Для глобального поиска нужно минимум 3 символа (ограничение API)"
            )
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
def lenza_get_attachments(chat_hash: str, limit: int = 50,
                          before: int | None = None,
                          after: int | None = None,
                          order: str | None = None) -> list:
    """Файлы чата: имя, тип, размер, url, hash сообщения.

    before / after — ID сообщения-якоря для ленты; order — ASC или DESC.
    """
    params = {"limit": client.clamp(limit, 50, MAX_ATTACHMENTS)}
    if before is not None:
        params["before"] = before
    if after is not None:
        params["after"] = after
    if order:
        order_up = order.upper()
        if order_up not in ("ASC", "DESC"):
            raise client.LenzaError(
                f"order {order!r} неизвестен, ожидается: ASC, DESC")
        params["order"] = order_up
    data = client.get(f"/chat/{chat_hash}/attachments", params)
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
    """Последнее сообщение сразу по нескольким чатам, одним запросом.

    chat_hashes — список hash чатов. Для саммари «что нового по всем каналам».
    Пустой список — по всем видимым чатам.
    """
    params = {}
    if chat_hashes:
        # hash передаётся через запятую: при повторении параметра API
        # учитывает только последнее значение и отдаёт один чат
        params["hash"] = ",".join(chat_hashes)

    data = client.get("/chat/last_messages", params)
    if not isinstance(data, dict):
        return []

    # ответ — {"<hash чата>": Сообщение | null}
    pairs = [(h, m) for h, m in data.items() if isinstance(m, dict)]
    names = user_names({m.get("user_hash") for _, m in pairs})

    out = []
    for chat_hash, message in pairs:
        slim = parsing.slim_message(message)
        # в батче приходит облегчённое сообщение: только user_hash
        slim["author"] = names.get(message.get("user_hash"))
        slim["author_hash"] = message.get("user_hash")
        slim["chat_hash"] = chat_hash
        out.append(slim)
    return parsing.newest_first_slim(out)


@mcp.tool()
def lenza_get_common_chats(user_hash: str) -> list:
    """Общие чаты с пользователем — 'с кем обсуждали' по конкретному человеку."""
    return parsing.as_list(client.get(f"/user/{user_hash}/chat/together"))


@mcp.tool()
def lenza_get_online_status(user_hashes: list[str]) -> list:
    """Когда пользователи были в сети последний раз (батч).

    Пустой список — вся контактная книга. Возвращает имя, hash и время
    последнего онлайна в ISO-формате.
    """
    params = {}
    if user_hashes:
        # по спеке explode: false — hash передаётся через запятую. При
        # повторении параметра API возвращал только одного пользователя
        params["hash"] = ",".join(user_hashes)

    data = client.get("/user/online/last", params)
    if not isinstance(data, dict):
        return []

    names = user_names(data.keys())
    out = [{
        "user_hash": h,
        "name": names.get(h),
        # значения приходят в секундах Unix
        "last_online": parsing.ts_to_iso(ts * 1_000_000 if ts else None),
    } for h, ts in data.items() if isinstance(ts, (int, float))]
    out.sort(key=lambda x: x["last_online"] or "", reverse=True)
    return out


@mcp.tool()
def lenza_get_who_read(message_hash: str) -> list:
    """Кто прочитал сообщение."""
    return parsing.as_list(client.get(f"/message/{message_hash}/who_read"))


@mcp.tool()
def lenza_get_chat_links(chat_hash: str, search: str | None = None,
                         order: str | None = None) -> list:
    """Ссылки, которыми делились в чате. search — подстрока, order — ASC/DESC."""
    params = {}
    if search:
        params["s"] = search
    if order:
        order_up = order.upper()
        if order_up not in ("ASC", "DESC"):
            raise client.LenzaError(
                f"order {order!r} неизвестен, ожидается: ASC, DESC")
        params["order"] = order_up
    return parsing.as_list(client.get(f"/chat/{chat_hash}/links", params or None))


@mcp.tool()
def lenza_search_messages_fast(query: str, scope: str | None = None,
                               before: str | None = None,
                               limit: int = 20, offset: int = 0) -> dict:
    """Быстрый поиск сообщений и ответов тредов (GET /search/message-new).

    query — строка поиска (минимум 3 символа).
    scope: None (все чаты) или 'private' (только чаты вне серверов арены).
    before — hash сообщения-курсора для следующей страницы.
    """
    q = (query or "").strip()
    if len(q) < 3:
        raise client.LenzaError("Для быстрого поиска нужно минимум 3 символа")
    if scope is not None and scope != "private":
        raise client.LenzaError(
            f"scope {scope!r} неизвестен, ожидается: None или 'private'")

    params = {
        "s": q,
        "limit": client.clamp(limit, 20, MAX_SEARCH),
        "offset": max(0, int(offset)),
    }
    if scope:
        params["scope"] = scope
    if before:
        params["before"] = before

    data = client.get("/search/message-new", params)
    if isinstance(data, dict):
        msgs = data.get("messages")
        if msgs is None:
            msgs = data.get("items")
        if msgs is None:
            msgs = data.get("item")
        out = {"messages": parsing.slim_messages(msgs)} if msgs is not None else {}
        for k, v in data.items():
            if k not in ("messages", "items", "item"):
                out[k] = v
        return out
    return {"messages": parsing.slim_messages(parsing.as_dicts(data))}


@mcp.tool()
def lenza_get_messages_by_hashes(message_hashes: list[str]) -> list:
    """Полные сообщения списком по их hash (одним запросом, порядок сохраняется)."""
    hashes = [h for h in (message_hashes or []) if h]
    if not hashes:
        raise client.LenzaError("Не указаны hash сообщений")
    data = client.get("/messages", {"ids": ",".join(hashes)})
    return parsing.slim_messages(parsing.as_dicts(data))
