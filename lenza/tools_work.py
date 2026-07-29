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

from . import client, parsing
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
    if creator:
        out["created_by"] = {"hash": creator, "name": names.get(creator)}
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
        out["checklist"] = {"total": len(checklist), "done": done}
    if w.get("count_file"):
        out["count_file"] = w["count_file"]
    return out


def _work_hashes(works):
    """Все user-hash'и из карточек задач — для пакетного резолва имён."""
    hashes = set()
    for w in works:
        for key in ("created_by",):
            if w.get(key):
                hashes.add(w[key])
        for key in ("users", "followers"):
            for it in w.get(key) or []:
                h = it.get("user_hash") if isinstance(it, dict) else it
                if h:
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
