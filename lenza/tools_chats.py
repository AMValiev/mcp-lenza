"""Управление чатами: создание, участники, название, описание, архив, выгрузка.

Часть операций необратима или заметна всем участникам — в подсказках таких
инструментов это сказано прямо, чтобы модель не вызывала их «на всякий
случай»: выход из чата, удаление участника, удаление чата.
"""

from . import client, parsing
from .app import invalidate_chats, mcp

CHAT_TYPES = ("group", "channel", "forum_public", "forum_private")


@mcp.tool()
def lenza_create_chat(title: str, chat_type: str = "group",
                      description: str = "",
                      user_hashes: list[str] | None = None,
                      section_id: str | None = None,
                      avatar_hash: str | None = None) -> dict:
    """Создать чат и сразу добавить участников.

    chat_type: group (обычная группа), channel (канал, пишут админы),
    forum_public / forum_private (форум).
    user_hashes — кого добавить; себя добавлять не нужно.
    section_id — ID секции/папки; по умолчанию секция CHANNEL.
    avatar_hash — hash загруженного аватара чата.
    """
    if chat_type not in CHAT_TYPES:
        raise client.LenzaError(
            f"Тип чата {chat_type!r} неизвестен, ожидается: "
            f"{', '.join(CHAT_TYPES)}")
    if not title.strip():
        raise client.LenzaError("Название чата не может быть пустым")

    # В Lenza v5.0 каналы и группы создаются единым методом type="group";
    # прямой тип "channel" блокируется бэкендом (ошибка CHAT_0138).
    api_type = "group" if chat_type == "channel" else chat_type
    body = {
        "title": title,
        "type": api_type,
        "to_users": [],
        "is_voice": False,
        "is_company": False,
    }
    if description:
        body["description"] = description
    if section_id:
        body["section_id"] = section_id
    if avatar_hash:
        body["avatar_hash"] = avatar_hash

    data = client.post("/chat", body)
    invalidate_chats()  # иначе новый чат не видно в списке до минуты
    chat = data.get("item") if isinstance(data, dict) else None
    chat = chat if isinstance(chat, dict) else (data or {})
    chat_hash = chat.get("hash")

    # Привязка к секции пользователя: сначала ищем CHANNEL, а не STARRED (sections[0])
    if chat_hash:
        try:
            sec_id = section_id or chat.get("section_id")
            if not sec_id:
                sections = client.get("/section")
                if isinstance(sections, list) and sections:
                    ch_sec = next(
                        (s for s in sections
                         if isinstance(s, dict) and s.get("type") == "CHANNEL"),
                        None,
                    )
                    first = ch_sec or (
                        sections[0] if isinstance(sections[0], dict) else None
                    )
                    sec_id = first.get("id") if first else None
            if sec_id:
                client.put(f"/section/{sec_id}/{chat_hash}")
        except client.LenzaError:
            pass

    added = []
    if chat_hash and user_hashes:
        added = lenza_add_users(chat_hash, user_hashes).get("added", [])

    return {"chat_hash": chat_hash, "title": chat.get("title") or title,
            "type": chat.get("type") or chat_type, "added_users": added}


@mcp.tool()
def lenza_add_users(chat_hash: str, user_hashes: list[str]) -> dict:
    """Добавить участников в чат. Они увидят чат и получат уведомление."""
    if not user_hashes:
        raise client.LenzaError("Не указаны участники для добавления")
    # массив в query — через запятую (в спеке explode: false)
    client.post(f"/chat/{chat_hash}/user", {"users": ",".join(user_hashes)})
    return {"chat_hash": chat_hash, "added": list(user_hashes)}


@mcp.tool()
def lenza_remove_user(chat_hash: str, user_hash: str) -> dict:
    """Удалить участника из чата.

    Необратимо: вернуть человека можно только заново добавив, а историю он
    после возврата может не увидеть. Вызывать только по явной просьбе.
    """
    client.delete(f"/chat/{chat_hash}/user", {"users": user_hash})
    return {"chat_hash": chat_hash, "removed": user_hash}


@mcp.tool()
def lenza_leave_chat(chat_hash: str) -> dict:
    """Покинуть чат/группу от своего имени (DELETE /chat/{hash}/out).

    Необратимо: вернуться самостоятельно нельзя, потребуется приглашение.
    Вызывать только по явной просьбе.
    """
    client.delete(f"/chat/{chat_hash}/out")
    invalidate_chats()  # иначе покинутый чат ещё до минуты висит в списке
    return {"chat_hash": chat_hash, "left": True}


@mcp.tool()
def lenza_delete_chat(chat_hash: str) -> dict:
    """Полностью УДАЛИТЬ канал или группу целиком (DELETE /chat/{hash}/delete).

    Необратимо: удаляет канал/группу для ВСЕХ участников.
    Вызывать только по явной просьбе пользователя.
    """
    client.delete(f"/chat/{chat_hash}/delete")
    invalidate_chats()
    return {"chat_hash": chat_hash, "deleted": True}


@mcp.tool()
def lenza_set_chat_title(chat_hash: str, title: str) -> dict:
    """Переименовать чат. Новое название видят все участники."""
    if not title.strip():
        raise client.LenzaError("Название чата не может быть пустым")
    client.patch(f"/chat/{chat_hash}", {"title": title})
    return {"chat_hash": chat_hash, "title": title}


@mcp.tool()
def lenza_set_chat_description(chat_hash: str, description: str) -> dict:
    """Изменить описание чата. Пустая строка — убрать описание."""
    client.patch(f"/chat/{chat_hash}", {"description": description})
    return {"chat_hash": chat_hash, "description": description}


@mcp.tool()
def lenza_archive_chat(chat_hash: str, restore: bool = False) -> dict:
    """Убрать чат в архив или вернуть из архива.

    restore=True — достать обратно. Архивация обратима и видна всем
    участникам канала или группы.
    """
    if restore:
        client.delete(f"/chat/{chat_hash}/archive")
    else:
        client.post(f"/chat/{chat_hash}/archive")
    invalidate_chats()
    return {"chat_hash": chat_hash, "archived": not restore}


@mcp.tool()
def lenza_get_chat_export(chat_hash: str, from_date: str | None = None,
                          to_date: str | None = None) -> dict:
    """Выгрузка переписки чата за период.

    from_date / to_date — даты в формате ГГГГ-ММ-ДД. Возвращает ответ API
    как есть: обычно ссылку на файл выгрузки.
    """
    params = {}
    if from_date:
        params["from_date"] = from_date
    if to_date:
        params["to_date"] = to_date
    data = client.get(f"/chat/{chat_hash}/export", params)
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_get_thread_count() -> dict:
    """Общее число тредов у меня по всем чатам.

    Разбивки по чатам API не даёт: ручка отдаёт одно и то же число при любом
    параметре. Треды конкретного чата видны в полях thread у его сообщений.
    """
    data = client.get("/chat/thread/count")
    return {"threads_total": data.get("count") if isinstance(data, dict)
            else data}


@mcp.tool()
def lenza_get_chat_settings(chat_hash: str) -> dict:
    """Свойства и права чата: тип, моя роль, кто может писать, история.

    Числа участников тут нет — их список отдаёт lenza_get_chat_users.
    """
    info = client.get("/chat/info", {"hash": chat_hash})
    info = info if isinstance(info, dict) else {}
    settings = info.get("settings")
    settings = settings if isinstance(settings, dict) else {}
    return {
        "chat_hash": chat_hash,
        "title": info.get("title"),
        "type": info.get("type"),
        "description": info.get("description"),
        "my_role": info.get("role"),
        "created": parsing.ts_to_iso(info.get("created_at")),
        "history_visible": settings.get("view_history"),
        "who_can_write": settings.get("write_message_who"),
        "can_add_users": settings.get("user_add_user"),
        "reactions_allowed": settings.get("add_reaction"),
    }
