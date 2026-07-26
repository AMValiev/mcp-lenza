"""Экземпляр FastMCP и общие помощники инструментов.

Отдельный модуль, чтобы модули инструментов импортировали `mcp` без
циклической зависимости через пакет.
"""

from mcp.server.fastmcp import FastMCP

from . import client, config, parsing

mcp = FastMCP("lenza")

# Кэш профиля: свой hash нужен, чтобы отличать «мои» сообщения и упоминания
_profile_cache = client.TTLCache(ttl=300)
# Кэш списка чатов: используется резолвом hash и батч-выборками
_chats_cache = client.TTLCache(ttl=60)
# Карта hash -> имя. Живёт дольше: имена меняются редко, а запрос профиля
# на каждого автора в облегчённых выдачах стоит дорого.
_names_cache = client.TTLCache(ttl=900)


def profile(force=False):
    return _profile_cache.get(lambda: client.get("/profile") or {}, force=force)


def my_user_hash():
    data = profile()
    return data.get("hash") if isinstance(data, dict) else None


def all_chats(force=False):
    """Полный список чатов. `created` — обёртка Lenza для /chat/get."""
    def load():
        data = client.get("/chat/get", {"no_counters": "true"})
        return parsing.as_dicts(data)
    return _chats_cache.get(load, force=force)


def invalidate_chats():
    """Сбросить кэш списка чатов.

    Вызывается после операций, меняющих состав моих чатов (создание, выход,
    архивация): иначе следующий запрос отдаёт список до 60 секунд устаревшим,
    и созданный чат «не появляется», а покинутый «остаётся».
    """
    _chats_cache.clear()


def user_names(hashes):
    """hash пользователя -> отображаемое имя, с кэшем.

    Нужно там, где сообщение приходит облегчённым: в списке чатов и в
    батче последних сообщений есть только `user_hash`, без объекта `user`.
    Справочник `GET /user` берётся одним запросом и покрывает большинство;
    недостающие имена дозапрашиваются точечно и остаются в кэше.
    """
    wanted = {h for h in hashes if h}
    if not wanted:
        return {}

    known = _names_cache.get(_load_user_directory)
    missing = wanted - known.keys()
    for h in missing:
        try:
            data = client.get(f"/user/{h}")
        except client.LenzaError:
            known[h] = None  # нет доступа к профилю: не дёргаем повторно
            continue
        known[h] = _display_name(data) if isinstance(data, dict) else None
    return {h: known.get(h) for h in wanted}


def _load_user_directory():
    try:
        users = parsing.as_dicts(client.get("/user"))
    except client.LenzaError:
        return {}
    return {u["hash"]: _display_name(u) for u in users if u.get("hash")}


def _display_name(user):
    full = " ".join(x for x in (user.get("name"), user.get("surname")) if x).strip()
    return (user.get("display_nickname") or user.get("nickname")
            or full or user.get("login") or None)


def resolve_login(login_or_hash):
    """Логин -> путь запроса профиля. Короткий логин требует домена."""
    value = (login_or_hash or "").strip()
    if parsing.UUID_RE.match(value):
        return f"/user/{value}"
    if "@" not in value:
        value = f"{value}@{config.DOMAIN}"
    return f"/user/by-login/{value}"
