"""Проекты и задачи (раздел Work API Lenza): спейсы, проекты, работы, события.

Особенности раздела, отличающие его от сообщений:
  * id задач/проектов/спейсов — integer, не hash;
  * время (created_at, deadline, ...) — секунды Unix; parsing.ts_to_iso
    определяет единицы сам, отдельный конвертер не нужен;
  * массивы в query — CSV-строкой (explode: false), списки requests
    передавать нельзя: API молча возьмёт только последнее значение;
  * создание/редактирование — недокументированные dot-методы
    (work.addWork, work.editWork, ...), найдены пробами 2026-07-29;
  * массовые операции (/work/item/*) при частичной ошибке отвечают
    HTTP 400 с картой {work_id: {errCode, errMsg}} внутри response.

Комментарии к задаче — это автоматически созданный тред (thread_hash
в карточке): читаются lenza_get_messages, добавляются lenza_work_add_comment.
"""

import json

from . import client, parsing, tools_write
from .app import mcp, user_names

# Потолок страницы у /work/works и /work/event/group (из спеки)
WORK_PAGE_MAX = 100

WORK_EVENT_TYPES = ("NEW", "SNOOZE", "DELETE")

WORK_SORTS = ("none", "priority", "deadline", "user", "created")


def _csv(values):
    """Список -> CSV для query. Пустое -> None (параметр не передаётся)."""
    if not values:
        return None
    return ",".join(str(v) for v in values)


def _path_id(value, what="идентификатор"):
    """Идентификатор, подставляемый в путь запроса: без сепараторов и точек."""
    text = str(value or "").strip()
    if not text or any(x in text for x in ("/", "\\", "..")):
        raise client.LenzaError(f"Недопустимый {what}: {value!r}")
    return text


def _slim_user_list(items, names):
    """Исполнители/наблюдатели: бывают hash-строками и dict с user_hash."""
    out = []
    for it in items or []:
        h = it.get("user_hash") if isinstance(it, dict) else it
        if h:
            out.append({"hash": h, "name": names.get(h)})
    return out


def _slim_work(w, names=None):
    """Задача для LLM: нормализованные поля, время в ISO, имена участников."""
    if not isinstance(w, dict):
        return {}
    names = names or {}
    out = {
        "id": w.get("id"),
        "number": w.get("number"),
        "title": w.get("content"),
        "status": w.get("status_title"),
        "status_id": w.get("status_id"),
        "priority": w.get("priority"),
        "project_id": w.get("project_id"),
        "space_id": w.get("space_id"),
        "created": parsing.ts_to_iso(w.get("created_at")),
        "updated": parsing.ts_to_iso(w.get("updated_at")),
        "deadline": parsing.ts_to_iso(w.get("deadline")),
        "short_link": w.get("short_link"),
        "thread_hash": w.get("thread_hash"),
        "is_deleted": w.get("is_deleted"),
    }
    if w.get("description"):
        out["description"] = w["description"]
    if w.get("parent_id"):
        out["parent_id"] = w["parent_id"]
        out["parent_title"] = w.get("parent_content")
    creator = w.get("created_by")
    if isinstance(creator, str):
        out["created_by"] = {"hash": creator, "name": names.get(creator)}
    elif isinstance(creator, dict):
        h = creator.get("hash") or creator.get("user_id")
        name = names.get(h) if isinstance(h, str) else creator.get("name")
        out["created_by"] = {"hash": str(h) if h else None,
                             "name": name or None}
    tags = [{"id": t.get("id"), "title": t.get("title")}
            for t in parsing.as_dicts(w.get("tags"))]
    if tags:
        out["tags"] = tags
    executors = _slim_user_list(w.get("users"), names)
    if executors:
        out["executors"] = executors
    followers = _slim_user_list(w.get("followers"), names)
    if followers:
        out["followers"] = followers
    checklist = parsing.as_dicts(w.get("checklist"))
    if checklist:
        done = sum(1 for c in checklist if c.get("finish"))
        # id пунктов нужны, чтобы ставить галочки (lenza_work_set_checklist_done)
        items = []
        for c in checklist:
            item = {"id": c.get("id"), "content": c.get("content"),
                    "done": bool(c.get("finish"))}
            # исполнитель пункта: в карточке задачи это `user`,
            # в /work.getCheckListId — `user_hash`
            executor = c.get("user") or c.get("user_hash")
            if isinstance(executor, str) and executor:
                item["executor"] = {"hash": executor,
                                    "name": names.get(executor)}
            items.append(item)
        out["checklist"] = {"total": len(checklist), "done": done,
                            "items": items}
    if w.get("count_file"):
        out["count_file"] = w["count_file"]
    return out


def _work_hashes(works):
    """Все user-hash'и из карточек задач — для пакетного резолва имён."""
    hashes = set()
    for w in works:
        creator = w.get("created_by")
        if isinstance(creator, str):
            hashes.add(creator)
        elif isinstance(creator, dict) and creator.get("hash"):
            hashes.add(creator["hash"])
        for key in ("users", "followers", "checklist"):
            for it in w.get(key) or []:
                if isinstance(it, dict):
                    h = it.get("user_hash") or it.get("user")
                else:
                    h = it if isinstance(it, str) else None
                if isinstance(h, str) and h:
                    hashes.add(h)
    return hashes

def _slim_works(data, limit=None):
    """Список работ из ответа /work/works с резолвом имён одним проходом."""
    works = parsing.as_dicts((data or {}).get("item") if isinstance(data, dict)
                             else data)
    names = user_names(_work_hashes(works))
    out = [_slim_work(w, names) for w in works]
    return out[:limit] if limit else out


@mcp.tool()
def lenza_work_list_spaces(archive: bool = False) -> list:
    """Список спейсов и их проектов с колонками статусов.

    archive=True — только архивные проекты (по умолчанию активные).
    id спейсов/проектов/статусов отсюда нужны остальным work-инструментам.
    """
    data = client.get("/work/list", {"archive": "true" if archive else "false"})
    spaces = parsing.as_dicts(data.get("item") if isinstance(data, dict) else data)
    out = []
    for sp in spaces:
        projects = []
        for p in parsing.as_dicts(sp.get("project")):
            status = p.get("status") if isinstance(p.get("status"), dict) else {}
            projects.append({
                "id": p.get("id"),
                "title": p.get("title"),
                "count_work": p.get("count"),
                "type": p.get("type"),
                "statuses": {
                    group: [{"id": s.get("id"), "title": s.get("title")}
                            for s in parsing.as_dicts(status.get(group))]
                    for group in ("active", "closed")
                },
            })
        out.append({"id": sp.get("id"), "title": sp.get("title"),
                    "is_system": sp.get("is_system"), "projects": projects})
    return out


@mcp.tool()
def lenza_work_get_project(project_id: int) -> dict:
    """Карточка проекта: название, участники, статусы-колонки, счётчики."""
    data = client.get(f"/work/project/{project_id}")
    if not isinstance(data, dict):
        return {"result": data}
    out = dict(data)
    for key in ("created_at", "updated_at"):
        if out.get(key):
            out[key] = parsing.ts_to_iso(out[key])
    users = parsing.as_dicts(out.get("users"))
    names = user_names({u.get("user_hash") for u in users if u.get("user_hash")})
    out["users"] = [{"hash": u.get("user_hash"),
                     "name": names.get(u.get("user_hash")),
                     "role": u.get("role")} for u in users]
    return out


@mcp.tool()
def lenza_work_list(project_id: int | None = None,
                    space_id: int | None = None,
                    work_id: int | None = None,
                    status_ids: list[int] | None = None,
                    priority: int | None = None,
                    deadline: int | None = None,
                    user_hashes: list[str] | None = None,
                    tag_ids: list[int] | None = None,
                    search: str | None = None,
                    sort: str = "none",
                    sort_type: str = "asc",
                    view_child: bool = False,
                    view_closed: bool = False,
                    my_created: bool = False,
                    my_assigned: bool = False,
                    my_collab: bool = False,
                    my_unread: bool = False,
                    in_archive: bool = False,
                    include_deleted: bool = False,
                    offset: int = 0,
                    limit: int = 40) -> list:
    """Список задач (работ) с фильтрами.

    Обычно нужен project_id (из lenza_work_list_spaces). work_id вернёт
    подзадачи указанной задачи. priority 0-6, deadline — фильтр по сроку.
    sort: none/priority/deadline/user/created, sort_type: asc/desc.
    my_* — срезы «мои»: созданные мной / назначенные мне / где я соисполнитель
    / с непрочитанными комментариями. limit максимум 100.
    ВНИМАНИЕ: include_deleted бесполезен — проверено на живом API, удалённые
    задачи не возвращаются списком вообще (и карточка отвечает «not found»);
    восстановить можно только по известному id через lenza_work_restore.
    Комментарии к задаче читаются lenza_get_messages(chat_hash=thread_hash).
    """
    if sort not in WORK_SORTS:
        raise client.LenzaError(
            f"sort {sort!r} неизвестен, ожидается: {', '.join(WORK_SORTS)}")
    limit = client.clamp(limit, 40, WORK_PAGE_MAX)
    params = {
        "project_id": project_id, "space_id": space_id, "work_id": work_id,
        "status_id": _csv(status_ids), "filter_priority": priority,
        "filter_deadline": deadline, "filter_user": _csv(user_hashes),
        "filter_tag": _csv(tag_ids), "filter_content": search,
        "sort": sort, "sort_type": sort_type, "offset": offset, "limit": limit,
    }
    for flag, name in ((view_child, "view_child"), (view_closed, "view_closed"),
                       (my_created, "my_created"), (my_assigned, "my_assigned"),
                       (my_collab, "my_collab"), (my_unread, "my_unread"),
                       (in_archive, "in_archive"), (include_deleted, "is_delete")):
        if flag:
            params[name] = "true"
    params = {k: v for k, v in params.items() if v is not None}
    data = client.get("/work/works", params)
    return _slim_works(data, limit)


@mcp.tool()
def lenza_work_get(work_id: int) -> dict:
    """Полная карточка задачи по id.

    Комментарии — тред задачи: lenza_get_messages(chat_hash=thread_hash),
    добавить — lenza_work_add_comment. Файлы задачи — в полях file/count_file.
    """
    data = client.get(f"/work/work/{work_id}")
    if not isinstance(data, dict):
        return {"result": data}
    names = user_names(_work_hashes([data]))
    return _slim_work(data, names)


@mcp.tool()
def lenza_work_get_by_link(link: str) -> dict:
    """Карточка задачи по короткой ссылке (short_link из карточки задачи)."""
    data = client.get("/work/work/link", {"link": link})
    if not isinstance(data, dict):
        return {"result": data}
    names = user_names(_work_hashes([data]))
    return _slim_work(data, names)


@mcp.tool()
def lenza_work_my(work_type: str = "todo",
                  status_id: int | None = None,
                  priority: int | None = None,
                  deadline: int | None = None,
                  tag_ids: list[int] | None = None,
                  search: str | None = None,
                  sort: str = "none",
                  sort_type: str = "asc") -> dict:
    """Мои задачи: work_type = todo (активные) / done / closed.

    sort: none/priority/deadline/user. Ответ сгруппирован по статусам
    (структуру задаёт сервер), задачи внутри нормализованы.
    """
    if work_type not in ("todo", "done", "closed"):
        raise client.LenzaError(
            f"work_type {work_type!r} неизвестен, ожидается: todo, done, closed")
    if sort not in ("none", "priority", "deadline", "user"):
        raise client.LenzaError(
            f"sort {sort!r} неизвестен для «моих задач»: "
            "none, priority, deadline, user")
    params = {"type": work_type, "sort_field": sort, "sort_type": sort_type,
              "filter_status": status_id, "filter_priority": priority,
              "filter_deadline": deadline, "filter_tag": _csv(tag_ids),
              "filter_content": search}
    params = {k: v for k, v in params.items() if v is not None}
    data = client.get("/work.getWorskAssignedToMe", params)
    if not isinstance(data, dict):
        return {"result": data}
    # внутри могут лежать списки задач — нормализуем их рекурсивно
    return _norm_work_groups(data)


def _norm_work_groups(node):
    """Проходит по вложенной структуре, задачи (dict с id+content) -> slim."""
    if isinstance(node, dict):
        if "id" in node and "content" in node and "status_id" in node:
            return _slim_work(node)
        return {k: _norm_work_groups(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_norm_work_groups(x) for x in node]
    return node


@mcp.tool()
def lenza_work_list_tabs(project_id: int | None = None,
                         space_id: int | None = None) -> list:
    """Табы (представления) проекта или спейса: id, название, тип."""
    params = {"project_id": project_id, "space_id": space_id}
    params = {k: v for k, v in params.items() if v is not None}
    data = client.get("/work/tab", params)
    tabs = parsing.as_dicts(data)
    return [{"id": t.get("id"), "title": t.get("title"), "type": t.get("type"),
             "is_private": t.get("is_private"), "order": t.get("order")}
            for t in tabs]


@mcp.tool()
def lenza_work_events(event_type: str = "NEW",
                      only_executor: bool = False,
                      only_mention: bool = False,
                      only_unread: bool = False,
                      only_read: bool = False,
                      offset: int = 0,
                      limit: int = 25) -> dict:
    """Лента событий по задачам с группировкой по задаче.

    event_type обязателен (default из спеки на сервере не работает):
    NEW — новые, SNOOZE — отложенные, DELETE — удалённые.
    Фильтры: only_executor (где я исполнитель), only_mention (упоминания),
    only_unread / only_read. limit максимум 100.
    """
    event_type = event_type.upper()
    if event_type not in WORK_EVENT_TYPES:
        raise client.LenzaError(
            f"event_type {event_type!r} неизвестен, ожидается: "
            f"{', '.join(WORK_EVENT_TYPES)}")
    limit = client.clamp(limit, 25, WORK_PAGE_MAX)
    params = {"type": event_type, "offset": offset, "limit": limit}
    for flag, name in ((only_executor, "filter_executor"),
                       (only_mention, "filter_mention"),
                       (only_unread, "filter_unread"),
                       (only_read, "filter_read")):
        if flag:
            params[name] = "true"
    data = client.get("/work/event/group", params)
    return _norm_event_payload(data)


def _norm_event_payload(data):
    """События: список в item, время created_at/updated_at -> ISO."""
    if not isinstance(data, dict):
        return {"result": data}
    out = dict(data)
    items = parsing.as_dicts(out.get("item"))
    out["item"] = [_norm_event(e) for e in items]
    return out


def _norm_event(event):
    if not isinstance(event, dict):
        return event
    out = dict(event)
    for key in ("created_at", "updated_at", "date"):
        if out.get(key):
            out[key] = parsing.ts_to_iso(out[key])
    return out


@mcp.tool()
def lenza_work_event_count() -> dict:
    """Счётчики событий по задачам: {new, snooze}."""
    data = client.get("/work/event/group/count")
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_work_history(work_id: int) -> list:
    """История действий по задаче (статусы, правки, исполнители, файлы)."""
    data = client.get(f"/work/event/group/work/{work_id}/list")
    items = parsing.as_dicts(data.get("item") if isinstance(data, dict) else data)
    return [_norm_event(e) for e in items]


# ---------- Write: задачи ----------


def _parse_deadline(value):
    """Срок как Unix-секунды. Принимает int или ISO-дату/дату-время."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    from datetime import datetime
    text = str(value).strip()
    try:
        return int(datetime.fromisoformat(text).timestamp())
    except ValueError:
        raise client.LenzaError(
            f"deadline {value!r} не распознан: нужны Unix-секунды или "
            "ISO-дата вида 2026-08-01 или 2026-08-01T18:00") from None


def _check_item_result(data, work_ids):
    """Результат массовой /work/item/*: ошибки приходят картой {id: {errCode}}.

    HTTP 400 с такой картой client и так превратит в LenzaError; здесь ловим
    случай HTTP 200, где ошибки спрятаны внутри response.
    """
    if not isinstance(data, dict):
        return {"updated": list(work_ids), "result": data}
    failed = {k: v for k, v in data.items()
              if isinstance(v, dict) and "errCode" in v}
    if failed:
        raise client.LenzaError(
            "Ошибки по задачам: " + "; ".join(
                f"{k}: {v.get('errCode')} {v.get('errMsg')}"
                for k, v in failed.items()))
    return {"updated": list(work_ids)}


@mcp.tool()
def lenza_work_create(project_id: int, title: str, status_id: int,
                      description: str = "",
                      priority: int | None = None,
                      deadline: int | str | None = None,
                      parent_id: int | None = None,
                      executor_hashes: list[str] | None = None,
                      follower_hashes: list[str] | None = None) -> dict:
    """Создать задачу в проекте. Возвращает карточку новой задачи.

    status_id обязателен (колонки проекта — из lenza_work_list_spaces).
    priority 0-6. deadline — Unix-секунды или ISO-дата (2026-08-01[ T18:00]).
    parent_id — id родительской задачи для создания подзадачи.
    executor_hashes / follower_hashes — hash'и пользователей.
    ВНИМАНИЕ: executor_hashes при создании молча игнорируется, если человек
    не участник проекта — надёжнее назначать после создания через
    lenza_work_set_executors (он работает и для не-участников).
    """
    if not title.strip():
        raise client.LenzaError("Название задачи не может быть пустым")
    params = {"project_id": project_id, "content": title,
              "status_id": status_id}
    if description:
        params["description"] = description
    if priority is not None:
        params["priority"] = priority
    dl = _parse_deadline(deadline)
    if dl:
        params["deadline"] = dl
    if parent_id:
        params["parent_id"] = parent_id
    if executor_hashes:
        params["users"] = _csv(executor_hashes)
    if follower_hashes:
        params["followers"] = _csv(follower_hashes)
    work_id = client.request("POST", "/work.addWork", params=params)
    if not isinstance(work_id, int):
        return {"result": work_id}
    return lenza_work_get(work_id)


@mcp.tool()
def lenza_work_update(work_id: int, title: str | None = None,
                      description: str | None = None) -> dict:
    """Изменить текст задачи: title и/или description."""
    if title is None and description is None:
        raise client.LenzaError("Нечего менять: укажите title или description")
    params = {"id": work_id}
    if title is not None:
        params["content"] = title
    if description is not None:
        params["description"] = description
    client.request("POST", "/work.editWork", params=params)
    return lenza_work_get(work_id)


@mcp.tool()
def lenza_work_add_comment(work_id: int, text: str,
                           mentions: list[dict] | str | None = None) -> dict:
    """Добавить комментарий к задаче.

    Комментарии — тред задачи (thread_hash в карточке): сообщение уходит
    туда с разметкой HTML/Markdown, как lenza_send_message. Читать
    комментарии — lenza_get_messages(chat_hash=thread_hash).
    """
    card = client.get(f"/work/work/{work_id}")
    thread_hash = card.get("thread_hash") if isinstance(card, dict) else None
    if not thread_hash:
        raise client.LenzaError(
            f"У задачи {work_id} нет треда комментариев (thread_hash)")
    clean, content = parsing.build_content(thread_hash, text, mentions)
    result = tools_write._send(thread_hash, content)
    return {"work_id": work_id, "thread_hash": thread_hash,
            "sent": bool(result)}


@mcp.tool()
def lenza_work_set_status(work_ids: list[int], status_id: int) -> dict:
    """Перевести задачи в статус (колонку). status_id — из списка проекта."""
    if not work_ids:
        raise client.LenzaError("Не указаны задачи")
    data = client.put("/work/item/status",
                      params={"works": _csv(work_ids), "status": status_id})
    return _check_item_result(data, work_ids)


@mcp.tool()
def lenza_work_set_deadline(work_ids: list[int],
                            deadline: int | str | None = None) -> dict:
    """Установить срок задачам. deadline=None — снять срок."""
    if not work_ids:
        raise client.LenzaError("Не указаны задачи")
    dl = _parse_deadline(deadline)
    data = client.put("/work/item/deadline",
                      params={"works": _csv(work_ids), "deadline": dl})
    return _check_item_result(data, work_ids)


@mcp.tool()
def lenza_work_set_priority(work_ids: list[int], priority: int) -> dict:
    """Установить приоритет задачам (0-6)."""
    if not work_ids:
        raise client.LenzaError("Не указаны задачи")
    if not 0 <= priority <= 6:
        raise client.LenzaError("Приоритет должен быть 0-6")
    data = client.put("/work/item/priority",
                      params={"works": _csv(work_ids), "priority": priority})
    return _check_item_result(data, work_ids)


@mcp.tool()
def lenza_work_set_executors(work_ids: list[int], user_hashes: list[str],
                             action: str = "add") -> dict:
    """Назначить (add) или снять (remove) исполнителей задач.

    user_hashes — hash'и пользователей (lenza_get_contacts / chat_users).
    """
    return _work_item_users("/work/item/executor", work_ids, user_hashes,
                            action, "исполнителей")


@mcp.tool()
def lenza_work_set_followers(work_ids: list[int], user_hashes: list[str],
                             action: str = "add") -> dict:
    """Подписать (add) или отписать (remove) наблюдателей задач."""
    return _work_item_users("/work/item/follower", work_ids, user_hashes,
                            action, "наблюдателей")


def _work_item_users(path, work_ids, user_hashes, action, what):
    if not work_ids or not user_hashes:
        raise client.LenzaError(f"Нужны и задачи, и {what}")
    params = {"works": _csv(work_ids), "users": _csv(user_hashes)}
    if action == "add":
        data = client.request("POST", path, params=params)
    elif action == "remove":
        data = client.delete(path, params=params)
    else:
        raise client.LenzaError(f"action {action!r} неизвестен: add, remove")
    return _check_item_result(data, work_ids)


@mcp.tool()
def lenza_work_set_tags(work_ids: list[int], tag_ids: list[int],
                        action: str = "add") -> dict:
    """Поставить (add) или снять (remove) теги у задач."""
    if not work_ids or not tag_ids:
        raise client.LenzaError("Нужны и задачи, и теги")
    params = {"works": _csv(work_ids), "tags": _csv(tag_ids)}
    if action == "add":
        data = client.request("POST", "/work/item/tag", params=params)
    elif action == "remove":
        data = client.delete("/work/item/tag", params=params)
    else:
        raise client.LenzaError(f"action {action!r} неизвестен: add, remove")
    return _check_item_result(data, work_ids)


@mcp.tool()
def lenza_work_create_tag(project_id: int, title: str,
                          color: str | None = None) -> dict:
    """Создать тег в проекте. Цвет из базы Lenza (blue_1, green_2, ...).

    Сервер может заменить запрошенный цвет на ближайший из своей базы —
    фактический смотрите в ответе.
    """
    if not title.strip():
        raise client.LenzaError("Название тега не может быть пустым")
    params = {"project_id": project_id, "title": title}
    if color:
        params["color"] = color
    data = client.request("POST", "/work.addTag", params=params)
    if isinstance(data, dict) and data.get("id"):
        return {"id": data["id"], "title": data.get("title"),
                "color": data.get("color_name")}
    return {"result": data}


@mcp.tool()
def lenza_work_delete_tag(tag_id: int) -> dict:
    """Удалить тег проекта. С задач тег при этом снимается."""
    client.delete("/work.delTag", {"id": tag_id})
    return {"deleted": tag_id}


@mcp.tool()
def lenza_work_add_checklist(work_id: int, content: str) -> dict:
    """Добавить пункт чек-листа к задаче. Возвращает id пункта.

    Список пунктов с их id — в карточке задачи (`checklist.items`).
    """
    if not content.strip():
        raise client.LenzaError("Текст пункта не может быть пустым")
    data = client.request("POST", "/work.addChecklist",
                       params={"work_id": work_id, "content": content})
    return {"work_id": work_id, "checklist_id": data
            if isinstance(data, int) else data}


@mcp.tool()
def lenza_work_set_checklist_done(checklist_id: int,
                                  done: bool = True) -> dict:
    """Отметить пункт чек-листа выполненным (done=False — снять галочку).

    checklist_id — id пункта из `checklist.items` карточки задачи или из
    ответа lenza_work_add_checklist.
    """
    client.request("PUT", "/work.editCheckListStatus",
                   params={"id": checklist_id,
                           "finish": "true" if done else "false"})
    return {"checklist_id": checklist_id, "done": done}


@mcp.tool()
def lenza_work_update_checklist(checklist_id: int,
                                content: str | None = None,
                                user_hash: str | None = None,
                                unassign: bool = False) -> dict:
    """Изменить пункт чек-листа: текст и/или исполнителя.

    user_hash — назначить исполнителя пункта, unassign=True — снять его.
    Галочка «выполнено» ставится отдельно (lenza_work_set_checklist_done).
    """
    params = {"id": checklist_id}
    if content is not None:
        if not content.strip():
            raise client.LenzaError("Текст пункта не может быть пустым")
        params["content"] = content
    if unassign:
        # снятие исполнителя: сервер ждёт именно строку null плюс флаг
        params["user_id"] = "null"
        params["user_delete"] = "true"
    elif user_hash:
        if not parsing.UUID_RE.match(user_hash):
            raise client.LenzaError(f"user_hash не похож на UUID: {user_hash!r}")
        params["user_id"] = user_hash
    if len(params) == 1:
        raise client.LenzaError(
            "Нечего менять: задайте content, user_hash или unassign")
    client.request("PUT", "/work.editCheckList", params=params)
    return {"checklist_id": checklist_id, "content": content,
            "user_hash": None if unassign else user_hash}


@mcp.tool()
def lenza_work_delete_checklist(checklist_id: int) -> dict:
    """Удалить пункт чек-листа."""
    client.delete("/work.delCheckList", {"id": checklist_id})
    return {"deleted_checklist": checklist_id}


def _work_delete_or_restore(work_ids, *, restore: bool) -> dict:
    """Удаление/восстановление задач без ретраев с проверкой при post-commit 500."""
    method, path = (
        ("PUT", "/work/item/restore") if restore
        else ("DELETE", "/work/item/delete")
    )
    try:
        data = client.request(
            method, path, params={"works": _csv(work_ids)}, retries=1,
        )
        return _check_item_result(data, work_ids)
    except client.LenzaError as err:
        text = str(err)
        if not any(tag in text for tag in ("OTHER_0001", "HTTP 500", "Сетевая ошибка")):
            raise
        for wid in work_ids:
            if restore:
                try:
                    card = client.get(f"/work/work/{wid}")
                except client.LenzaError:
                    raise err from None
                if not isinstance(card, dict) or not card.get("id"):
                    raise err from None
            else:
                try:
                    client.get(f"/work/work/{wid}")
                except client.LenzaError as get_err:
                    if "not found work" not in str(get_err).lower():
                        raise err from None
                else:
                    raise err from None
        return {"updated": list(work_ids)}


@mcp.tool()
def lenza_work_delete(work_ids: list[int]) -> dict:
    """Удалить задачи. Задача перестаёт читаться и листиться, но
    восстановима по id через lenza_work_restore.

    Повторное удаление уже удалённой задачи даёт ошибку WORK_0051
    «not access work». Удаление видно всем — вызывать по явной просьбе.
    """
    if not work_ids:
        raise client.LenzaError("Не указаны задачи")
    return _work_delete_or_restore(work_ids, restore=False)


@mcp.tool()
def lenza_work_restore(work_ids: list[int]) -> dict:
    """Восстановить удалённые задачи."""
    if not work_ids:
        raise client.LenzaError("Не указаны задачи")
    return _work_delete_or_restore(work_ids, restore=True)


@mcp.tool()
def lenza_work_attach_file(work_id: int, file_hash: str,
                           action: str = "add") -> dict:
    """Прикрепить (add) или открепить (remove) файл у задачи.

    file_hash — id вложения из lenza_upload_file (файл сначала грузится
    в хранилище Lenza).
    """
    file_hash = _path_id(file_hash, "file_hash")
    if action == "add":
        client.request("POST", f"/work/{work_id}/file/{file_hash}")
    elif action == "remove":
        client.delete(f"/work/{work_id}/file/{file_hash}")
    else:
        raise client.LenzaError(f"action {action!r} неизвестен: add, remove")
    return {"work_id": work_id, "file": file_hash,
            "attached": action == "add"}


# ---------- Write: проекты ----------

WORK_ACCESS_TYPES = ("USER", "OWNER", "MANAGER", "MANAGER_PLUS")

WORK_STATUS_GROUPS = ("draft", "active", "done", "closed")


def _save_status_order(project_id):
    """POST /work.saveStatus — фиксирует видимый порядок колонок на доске.

    Без этого вызова новая колонка остаётся с order=0 и не отображается
    в GUI Lenza (в swagger указан PUT, но сервер принимает только POST,
    а пустой параметр closed отклоняет с ошибкой `close is null`).
    При отсутствии закрытых колонок используется fallback PUT /work/status.
    """
    card = client.get(f"/work/project/{project_id}")
    st = card.get("status") or {}
    active_list = parsing.as_dicts(st.get("active"))
    closed_list = parsing.as_dicts(st.get("closed"))
    active_ids = [s["id"] for s in active_list if s.get("id")]
    closed_ids = [s["id"] for s in closed_list if s.get("id")]
    if closed_ids:
        params = {"active": _csv(active_ids) or "", "closed": _csv(closed_ids)}
        client.request("POST", "/work.saveStatus", params=params)
        return
    if active_ids:
        payload = []
        for idx, s in enumerate(active_list):
            if not s.get("id"):
                continue
            item = {
                "id": s["id"],
                "title": s.get("title") or "",
                "status": "active",
                "position": idx,
            }
            if s.get("color"):
                item["color"] = s["color"]
            payload.append(item)
        client.request(
            "PUT", "/work/status",
            params={"status": json.dumps(payload, ensure_ascii=False)},
        )


@mcp.tool()
def lenza_work_create_project(space_id: int, title: str,
                              description: str = "") -> dict:
    """Создать проект в спейсе. Проект виден участникам спейса."""
    if not title.strip():
        raise client.LenzaError("Название проекта не может быть пустым")
    params = {"space_id": space_id, "title": title}
    if description:
        params["description"] = description
    data = client.request("POST", "/work.addProject", params=params)
    if isinstance(data, int):
        return {"id": data}
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_work_copy_project(project_id: int,
                            with_access: bool = False,
                            with_fields: bool = False,
                            with_tags: bool = False,
                            with_tabs: bool = False,
                            with_statuses: bool = False,
                            with_settings: bool = False) -> dict:
    """Копировать проект. Флаги with_* — что переносить в копию."""
    flags = {"access": with_access, "field": with_fields, "tag": with_tags,
             "tab": with_tabs, "status": with_statuses,
             "setting": with_settings}
    params = {k: "true" for k, v in flags.items() if v}
    data = client.request("POST", f"/work/project/{project_id}/copy",
                          params=params)
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_work_set_user_access(project_id: int, user_hash: str,
                               access_type: str) -> dict:
    """Изменить права пользователя в проекте.

    access_type: USER, OWNER, MANAGER, MANAGER_PLUS.
    ВНИМАНИЕ: эндпоинт только ИЗМЕНЯЕТ существующую запись доступа
    (иначе WORK_0027 «not found access»); для добавления участника —
    lenza_work_add_project_users. После назначения прав проект
    становится приватным (особенность из спецификации API).
    """
    access_type = access_type.upper()
    if access_type not in WORK_ACCESS_TYPES:
        raise client.LenzaError(
            f"access_type {access_type!r} неизвестен, ожидается: "
            f"{', '.join(WORK_ACCESS_TYPES)}")
    if not parsing.UUID_RE.match(user_hash or ""):
        raise client.LenzaError(f"user_hash не похож на UUID: {user_hash!r}")
    client.put(f"/work/project/{project_id}/access/user/{user_hash}",
               params={"type": access_type})
    return {"project_id": project_id, "user_hash": user_hash,
            "access": access_type, "now_private": True}


def _edit_project_users(project_id, users):
    """PUT /work.editProject с JSON-списком users (перехваченный метод GUI).

    Список users заменяет состав проекта целиком — всегда передавать
    полный список (текущие + новые), иначе участники потеряются.
    """
    payload = json.dumps(users, ensure_ascii=False)
    return client.request("PUT", "/work.editProject",
                          params={"id": project_id, "users": payload})


@mcp.tool()
def lenza_work_add_project_users(project_id: int, user_hashes: list[str],
                                 role: str = "user") -> dict:
    """Добавить участников в проект. role: user / owner.

    Читает текущий состав и дополняет его (editProject заменяет список
    целиком). Уже существующие участники сохраняют свои роли.
    """
    if role not in ("user", "owner"):
        raise client.LenzaError(f"role {role!r} неизвестна: user, owner")
    for h in user_hashes:
        if not parsing.UUID_RE.match(h or ""):
            raise client.LenzaError(f"user_hash не похож на UUID: {h!r}")
    card = client.get(f"/work/project/{project_id}")
    current = parsing.as_dicts(card.get("users"))
    known = {u.get("user_hash") for u in current}
    users = [{"id": u["user_hash"],
              "owner" if "owner" in (u.get("role") or []) else "user": True}
             for u in current if u.get("user_hash")]
    added = []
    for h in user_hashes:
        if h in known:
            continue
        users.append({"id": h, role: True})
        added.append(h)
    if not added:
        return {"project_id": project_id, "added": [],
                "note": "все указанные пользователи уже в проекте"}
    _edit_project_users(project_id, users)
    return {"project_id": project_id, "added": added, "role": role}


@mcp.tool()
def lenza_work_remove_project_users(project_id: int,
                                    user_hashes: list[str]) -> dict:
    """Исключить участников из проекта (work.deleteProjectUser)."""
    removed, errors = [], {}
    for h in user_hashes:
        if not parsing.UUID_RE.match(h or ""):
            raise client.LenzaError(f"user_hash не похож на UUID: {h!r}")
        try:
            client.request("DELETE", "/work.deleteProjectUser",
                           params={"project_id": project_id, "user_id": h})
            removed.append(h)
        except client.LenzaError as e:
            errors[h] = str(e)
    result = {"project_id": project_id, "removed": removed}
    if errors:
        result["errors"] = errors
    return result


@mcp.tool()
def lenza_work_delete_project(project_id: int) -> dict:
    """Удалить проект вместе с задачами.

    Необратимо и видно всем участникам. Вызывать только по явной просьбе.
    """
    client.delete("/work.delProject", {"id": project_id})
    return {"deleted_project": project_id}


@mcp.tool()
def lenza_work_add_status(project_id: int, title: str,
                          group: str = "active", color: str = "blue_1",
                          position: int = 0) -> dict:
    """Добавить колонку статуса в проект.

    group: draft / active / done / closed. color — из базы Lenza
    (blue_1, green_2, coral_1, ...). Изменение существующих колонок
    через API не реализовано — только добавление и удаление.
    После создания порядок колонок фиксируется через work.saveStatus:
    без него новая колонка получает order=0 и не видна в GUI Lenza.
    """
    if group not in WORK_STATUS_GROUPS:
        raise client.LenzaError(
            f"group {group!r} неизвестна, ожидается: "
            f"{', '.join(WORK_STATUS_GROUPS)}")
    if not title.strip():
        raise client.LenzaError("Название статуса не может быть пустым")
    status = json.dumps([{"title": title, "status": group,
                          "position": position, "tmp_key": "mcp",
                          "color": color}], ensure_ascii=False)
    data = client.request("POST", "/work/status",
                          params={"project_id": project_id, "status": status})
    result = data if isinstance(data, dict) else {"result": data}
    try:
        _save_status_order(project_id)
    except client.LenzaError:
        # без saveStatus колонка остаётся с order=0 и не видна в GUI —
        # откатываем, чтобы не копить призрачные колонки при повторах
        new_id = None
        created = result.get("result") if "result" in result else None
        for s in parsing.as_dicts(created):
            if s.get("tmp_key") == "mcp" and s.get("id"):
                new_id = s["id"]
        if new_id:
            try:
                client.delete("/work.delStatus", {"id": new_id})
            except client.LenzaError:
                pass
        raise
    return result


@mcp.tool()
def lenza_work_edit_status(status_id: int, title: str | None = None,
                           color: str | None = None) -> dict:
    """Переименовать колонку статуса или сменить её цвет.

    Меняются только название и цвет: группу (active/closed) через этот
    метод переставить не удалось — параметр `status` сервер игнорирует.
    Порядок колонок задаётся отдельно, при добавлении и удалении.
    """
    params = {"id": status_id}
    if title is not None:
        if not title.strip():
            raise client.LenzaError("Название статуса не может быть пустым")
        params["title"] = title
    if color:
        params["color_name"] = color
    if len(params) == 1:
        raise client.LenzaError("Нечего менять: задайте title и/или color")
    client.request("PUT", "/work.editStatus", params=params)
    return {"status_id": status_id, "title": title, "color": color}


@mcp.tool()
def lenza_work_delete_status(status_id: int,
                             move_to_status_id: int | None = None) -> dict:
    """Удалить колонку статуса. Задачи из неё уйдут в move_to_status_id.

    Без move_to_status_id колонку с задачами удалить может не получиться.
    После удаления порядок оставшихся колонок пересохраняется (saveStatus).
    """
    params = {"id": status_id}
    if move_to_status_id:
        params["status_id"] = move_to_status_id
    # запоминаем проект колонки до удаления, чтобы пересохранить порядок
    owner_project = None
    for sp in lenza_work_list_spaces():
        for p in sp["projects"]:
            ids = [s["id"] for grp in ("active", "closed")
                   for s in p["statuses"].get(grp) or []]
            if status_id in ids:
                owner_project = p["id"]
                break
    client.delete("/work.delStatus", params)
    if owner_project:
        _save_status_order(owner_project)
    return {"deleted_status": status_id, "moved_to": move_to_status_id}


@mcp.tool()
def lenza_work_export_project(project_id: int,
                              save_path: str | None = None) -> dict:
    """Выгрузить все задачи проекта в CSV.

    API отдаёт не JSON, а готовый CSV (разделитель — точка с запятой).
    save_path — куда сохранить файл; без него CSV возвращается текстом.
    """
    csv_text = client.request("GET", f"/work/project/{project_id}/export",
                              raw=True)
    rows = max(csv_text.count("\n") - 1, 0)
    if save_path:
        import os
        parent = os.path.dirname(os.path.abspath(save_path))
        if not os.path.isdir(parent):
            raise client.LenzaError(f"Папка не существует: {parent}")
        with open(save_path, "w", encoding="utf-8-sig") as f:
            f.write(csv_text)
        return {"saved": save_path, "rows": rows}
    return {"csv": csv_text, "rows": rows}


# ---------- События: метки ----------

_EVENT_MARKS = {
    "read": ("POST", "read"), "unread": ("DELETE", "read"),
    "snooze": ("POST", "snooze"), "unsnooze": ("DELETE", "snooze"),
    "delete": ("POST", "delete"),
}


@mcp.tool()
def lenza_work_mark_event(event_id: str | int, action: str = "read",
                          snooze_until: int | None = None) -> dict:
    """Поставить/снять метку на событии ленты задач (event_id или work_id).

    action: read (прочитано), unread, snooze (отложить до snooze_until —
    Unix-секунды), unsnooze, delete (убрать из ленты).
    """
    if action not in _EVENT_MARKS:
        raise client.LenzaError(
            f"action {action!r} неизвестен, ожидается: "
            f"{', '.join(_EVENT_MARKS)}")
    method, kind = _EVENT_MARKS[action]
    params = {}
    if action == "snooze":
        if not snooze_until:
            raise client.LenzaError("Для snooze нужен snooze_until")
        params["value"] = snooze_until
    path = f"/work/event/group/work/{_path_id(event_id, 'event_id')}/{kind}"
    if method == "POST":
        client.request("POST", path, params=params)
    else:
        client.delete(path, params)
    return {"event_id": str(event_id), "action": action}


# ---------- Новые операции Work (v1.4.0) ----------

WORK_FIELD_TYPES = (
    "DROPDOWN", "TEXT", "TEXT_LONG", "EMAIL", "PHONE", "FILE", "MONEY",
    "COORDINATE", "RATING", "USER_PROJECT", "USER_COMPANY", "USER_CONTACT",
    "CHECKBOX", "TIME", "RANGE", "PROGRESS_DONE", "PROGRESS_CLOSED",
)


@mcp.tool()
def lenza_work_move(work_id: int, project_id: int, status_id: int) -> dict:
    """Перенести задачу в другой проект и статус (колонку)."""
    client.request(
        "PUT", "/work.moveWork",
        params={"id": work_id, "project_id": project_id, "status_id": status_id},
    )
    return {"work_id": work_id, "project_id": project_id, "status_id": status_id}


@mcp.tool()
def lenza_work_archive(work_id: int, restore: bool = False) -> dict:
    """Отправить задачу в архив или достать обратно (restore=True)."""
    path = "/work.setWorkUnArchive" if restore else "/work.setWorkArchive"
    client.request("PUT", path, params={"id": work_id})
    return {"work_id": work_id, "archived": not restore}


@mcp.tool()
def lenza_work_set_time(work_id: int,
                        date_start: str | int | None = None,
                        date_end: str | int | None = None,
                        with_start_time: bool = False,
                        with_end_time: bool = False) -> dict:
    """Задать интервал дат начала и окончания задачи (ГГГГ-ММ-ДД или Unix)."""
    if date_start is None and date_end is None:
        raise client.LenzaError("Задайте date_start и/или date_end")
    params = {
        "id": work_id,
        "date_start_time": str(bool(with_start_time)).lower(),
        "date_end_time": str(bool(with_end_time)).lower(),
    }
    if date_start is not None:
        params["date_start"] = _parse_deadline(date_start)
    if date_end is not None:
        params["date_end"] = _parse_deadline(date_end)
    client.request("PUT", "/work.setTime", params=params)
    return {"work_id": work_id,
            "date_start": params.get("date_start"),
            "date_end": params.get("date_end")}


@mcp.tool()
def lenza_work_get_project_fields(project_id: int) -> list:
    """Список пользовательских (custom) полей проекта."""
    data = client.request("GET", "/work.getProjectField",
                          params={"project_id": project_id})
    return parsing.as_dicts(data)


@mcp.tool()
def lenza_work_add_project_field(project_id: int, title: str,
                                 field_type: str,
                                 is_required: bool = False,
                                 is_multiple: bool = False,
                                 range_min: float | None = None,
                                 range_max: float | None = None,
                                 money_code: str | None = None) -> dict:
    """Создать пользовательское поле в проекте.

    field_type: DROPDOWN | TEXT | TEXT_LONG | EMAIL | PHONE | FILE | MONEY |
    COORDINATE | RATING | USER_PROJECT | USER_COMPANY | USER_CONTACT |
    CHECKBOX | TIME | RANGE | PROGRESS_DONE | PROGRESS_CLOSED.
    """
    if not title.strip():
        raise client.LenzaError("Название поля не может быть пустым")
    ft = (field_type or "").upper()
    if ft not in WORK_FIELD_TYPES:
        raise client.LenzaError(
            f"field_type {field_type!r} неизвестен, ожидается: "
            f"{', '.join(WORK_FIELD_TYPES)}")
    params = {
        "project_id": project_id,
        "title": title,
        "type": ft,
        "is_required": str(bool(is_required)).lower(),
        "is_multiple": str(bool(is_multiple)).lower(),
    }
    if range_min is not None:
        params["range_min"] = range_min
    if range_max is not None:
        params["range_max"] = range_max
    if money_code:
        params["money_code"] = money_code.upper()
    data = client.request("POST", "/work.addProjectField", params=params)
    if isinstance(data, str):
        return {"id": data}
    return data if isinstance(data, dict) else {"result": data}


@mcp.tool()
def lenza_work_edit_project_field(field_id: str,
                                  title: str | None = None,
                                  is_required: bool | None = None,
                                  is_multiple: bool | None = None,
                                  range_min: float | None = None,
                                  range_max: float | None = None,
                                  money_code: str | None = None) -> dict:
    """Изменить настройки пользовательского поля проекта по его UUID."""
    params = {"id": field_id}
    if title is not None:
        if not title.strip():
            raise client.LenzaError("Название поля не может быть пустым")
        params["title"] = title
    if is_required is not None:
        params["is_required"] = str(bool(is_required)).lower()
    if is_multiple is not None:
        params["is_multiple"] = str(bool(is_multiple)).lower()
    if range_min is not None:
        params["range_min"] = range_min
    if range_max is not None:
        params["range_max"] = range_max
    if money_code:
        params["money_code"] = money_code.upper()
    if len(params) == 1:
        raise client.LenzaError("Нечего менять: задайте хотя бы один параметр")
    data = client.request("PUT", "/work.setProjectField", params=params)
    return data if isinstance(data, dict) else {"field_id": field_id, "updated": True}
