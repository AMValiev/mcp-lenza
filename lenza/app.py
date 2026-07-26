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


def resolve_login(login_or_hash):
    """Логин -> путь запроса профиля. Короткий логин требует домена."""
    value = (login_or_hash or "").strip()
    if parsing.UUID_RE.match(value):
        return f"/user/{value}"
    if "@" not in value:
        value = f"{value}@{config.DOMAIN}"
    return f"/user/by-login/{value}"
