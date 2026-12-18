"""Живые проверки инструментов Work (проекты/задачи) против настоящего API.

Из обычного прогона исключены маркером `live`. Запуск вручную:

    pytest -m live tests/test_live_work.py

Границы записи: тесты создают собственный проект-песочницу в спейсе
SANDBOX_SPACE и удаляют его в конце прогона — чужие проекты не задеваются.
Каждый тест убирает за собой то, что создал; неудачная уборка —
предупреждение, а не молчание.
"""

import warnings

import pytest

from lenza import client, config, tools_work
from lenza.app import profile

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not config.TOKEN,
                       reason="нет токена: задайте LENZA_TOKEN или config.json"),
]

# Спейс, в котором разрешено создавать песочницу
SANDBOX_SPACE = 260352
SANDBOX_TITLE = "MCP автотест (песочница)"
# Арсен — единственный внешний человек, которого разрешено добавлять в тесты
ARSEN = "06389d9e-5693-4f34-8862-c14dee9ca2fa"


@pytest.fixture(scope="module")
def sandbox():
    """Свой проект на прогон: создаётся, отдаётся тестам, затем удаляется.

    Раньше id песочницы был захардкожен, но проект дважды удаляли снаружи и
    прогон падал целиком. Свой проект заодно гарантирует, что запись идёт
    только туда, куда можно.
    """
    created = tools_work.lenza_work_create_project(
        SANDBOX_SPACE, SANDBOX_TITLE, "Временный проект живых тестов MCP")
    project_id = created["id"]
    yield project_id
    try:
        tools_work.lenza_work_delete_project(project_id)
    except client.LenzaError as e:
        warnings.warn(f"не удалось удалить песочницу {project_id}: {e}",
                      stacklevel=1)


@pytest.fixture(scope="module")
def sandbox_statuses(sandbox):
    """Первая активная и первая закрытая колонка песочницы — живьём."""
    card = client.get(f"/work/project/{sandbox}")
    active = card["status"]["active"]
    closed = card["status"]["closed"]
    assert active and closed, "в песочнице нет колонок статусов"
    return active[0]["id"], closed[0]["id"]


@pytest.fixture
def temp_work(sandbox, sandbox_statuses):
    """Задача в песочнице на время теста; гарантированно удаляется после."""
    status_id, _ = sandbox_statuses
    card = tools_work.lenza_work_create(sandbox, "MCP автотест", status_id)
    work_id = card["id"]
    yield card
    try:
        tools_work.lenza_work_delete([work_id])
    except client.LenzaError as e:
        warnings.warn(f"не удалось удалить задачу {work_id}: {e}",
                      stacklevel=1)


def test_list_spaces_contains_sandbox(sandbox):
    spaces = tools_work.lenza_work_list_spaces()
    ids = [p["id"] for sp in spaces for p in sp["projects"]]
    assert sandbox in ids


def test_get_project_sandbox(sandbox):
    p = tools_work.lenza_work_get_project(sandbox)
    assert p["id"] == sandbox
    assert p["created_at"].endswith("+00:00")  # время нормализовано в ISO


def test_work_crud_cycle(temp_work, sandbox_statuses):
    work_id = temp_work["id"]
    todo, done = sandbox_statuses

    # правка текста
    card = tools_work.lenza_work_update(work_id, title="MCP автотест (правка)",
                                        description="описание")
    assert card["title"] == "MCP автотест (правка)"
    assert card["description"] == "описание"

    # комментарий уходит в тред задачи и читается оттуда
    res = tools_work.lenza_work_add_comment(work_id, "комментарий **автотест**")
    assert res["sent"] and res["thread_hash"]

    # статус, приоритет, дедлайн
    tools_work.lenza_work_set_status([work_id], done)
    tools_work.lenza_work_set_priority([work_id], 4)
    tools_work.lenza_work_set_deadline([work_id], "2026-12-31")
    card = tools_work.lenza_work_get(work_id)
    assert card["status_id"] == done
    assert card["priority"] == 4
    # дедлайн-дата ставится на локальную полночь — в ISO это вечер накануне UTC
    assert card["deadline"].startswith("2026-12-3")

    # обратно в активную колонку, чтобы не мусорить в закрытых
    tools_work.lenza_work_set_status([work_id], todo)


def test_work_tag_cycle(temp_work, sandbox):
    work_id = temp_work["id"]
    tag = tools_work.lenza_work_create_tag(sandbox, "mcp-автотест")
    try:
        tools_work.lenza_work_set_tags([work_id], [tag["id"]], "add")
        card = tools_work.lenza_work_get(work_id)
        assert any(t["id"] == tag["id"] for t in card.get("tags", []))
        tools_work.lenza_work_set_tags([work_id], [tag["id"]], "remove")
        card = tools_work.lenza_work_get(work_id)
        assert not card.get("tags")
    finally:
        try:
            tools_work.lenza_work_delete_tag(tag["id"])
        except client.LenzaError as e:
            warnings.warn(f"не удалось удалить тег {tag['id']}: {e}",
                          stacklevel=1)


def test_work_checklist_and_subtask(temp_work, sandbox, sandbox_statuses):
    work_id = temp_work["id"]
    status_id, _ = sandbox_statuses

    res = tools_work.lenza_work_add_checklist(work_id, "пункт автотеста")
    item_id = res["checklist_id"]
    assert item_id
    card = tools_work.lenza_work_get(work_id)
    assert card["checklist"]["total"] == 1
    assert card["checklist"]["done"] == 0
    # id пункта отдаётся в карточке — без него не поставить галочку
    assert card["checklist"]["items"][0]["id"] == item_id

    # галочка туда и обратно
    tools_work.lenza_work_set_checklist_done(item_id)
    assert tools_work.lenza_work_get(work_id)["checklist"]["done"] == 1
    tools_work.lenza_work_set_checklist_done(item_id, False)
    assert tools_work.lenza_work_get(work_id)["checklist"]["done"] == 0

    # правка текста
    tools_work.lenza_work_update_checklist(item_id, "пункт (правка)")
    card = tools_work.lenza_work_get(work_id)
    assert card["checklist"]["items"][0]["content"] == "пункт (правка)"

    # исполнитель пункта: назначить на себя и снять
    me = profile()["hash"]
    tools_work.lenza_work_update_checklist(item_id, user_hash=me)
    card = tools_work.lenza_work_get(work_id)
    assert card["checklist"]["items"][0]["executor"]["hash"] == me
    tools_work.lenza_work_update_checklist(item_id, unassign=True)
    card = tools_work.lenza_work_get(work_id)
    assert "executor" not in card["checklist"]["items"][0]

    tools_work.lenza_work_delete_checklist(item_id)
    assert not tools_work.lenza_work_get(work_id).get("checklist")

    sub = tools_work.lenza_work_create(sandbox, "подзадача автотеста",
                                       status_id, parent_id=work_id)
    try:
        children = tools_work.lenza_work_list(work_id=work_id)
        assert any(w["id"] == sub["id"] for w in children)
    finally:
        tools_work.lenza_work_delete([sub["id"]])


def test_work_delete_restore(temp_work):
    work_id = temp_work["id"]
    tools_work.lenza_work_delete([work_id])
    # удалённая задача не читается и не листится — проверено на живом API:
    # карточка отвечает 400 «not found work», is_delete-фильтр списка пуст
    with pytest.raises(client.LenzaError):
        tools_work.lenza_work_get(work_id)
    tools_work.lenza_work_restore([work_id])
    card = tools_work.lenza_work_get(work_id)
    assert card["is_deleted"] is False


def test_status_column_cycle(sandbox, sandbox_statuses):
    todo, _ = sandbox_statuses
    res = tools_work.lenza_work_add_status(sandbox, "MCP автотест",
                                           "active", "blue_1")
    new_id = res["result"][0]["id"]
    try:
        spaces = tools_work.lenza_work_list_spaces()
        titles = [s["title"] for sp in spaces for p in sp["projects"]
                  if p["id"] == sandbox
                  for s in p["statuses"]["active"]]
        assert "MCP автотест" in titles

        # переименование колонки и смена цвета
        tools_work.lenza_work_edit_status(new_id, "MCP автотест (правка)",
                                          "coral_1")
        card = client.get(f"/work/project/{sandbox}")
        renamed = next(s for s in card["status"]["active"]
                       if s["id"] == new_id)
        assert renamed["title"] == "MCP автотест (правка)"
        assert renamed["color_name"] == "coral_1"

        # saveStatus внутри add_status: колонка видна на доске (order > 0)
        orders = {s["id"]: s.get("order")
                  for s in card["status"]["active"]}
        assert orders.get(new_id), "колонка без order — не видна в GUI"
    finally:
        try:
            tools_work.lenza_work_delete_status(new_id,
                                                move_to_status_id=todo)
        except client.LenzaError as e:
            warnings.warn(f"не удалось удалить колонку {new_id}: {e}",
                          stacklevel=1)


def test_export_csv(temp_work, sandbox):
    # экспорт пустого проекта отдаёт пустое тело — с задачей есть заголовок
    out = tools_work.lenza_work_export_project(sandbox)
    assert out["csv"].startswith("id;number;")
    assert out["rows"] >= 1


def test_project_member_cycle(sandbox):
    """editProject + deleteProjectUser: добавить Арсена и убрать обратно."""
    out = tools_work.lenza_work_add_project_users(sandbox, [ARSEN])
    assert out["added"] == [ARSEN]
    try:
        card = client.get(f"/work/project/{sandbox}")
        hashes = {u.get("user_hash") for u in card.get("users") or []}
        assert ARSEN in hashes
    finally:
        out = tools_work.lenza_work_remove_project_users(sandbox, [ARSEN])
        assert out["removed"] == [ARSEN]
    card = client.get(f"/work/project/{sandbox}")
    hashes = {u.get("user_hash") for u in card.get("users") or []}
    assert ARSEN not in hashes


def test_events_and_my_readable(sandbox):
    # лента и «мои задачи» отвечают без ошибок (наполнение не гарантируем)
    assert "new" in tools_work.lenza_work_event_count()
    events = tools_work.lenza_work_events("NEW", limit=5)
    assert "item" in events
    my = tools_work.lenza_work_my("todo")
    assert isinstance(my, dict)
    tabs = tools_work.lenza_work_list_tabs(project_id=sandbox)
    assert tabs and tabs[0]["id"]


def test_work_archive_set_time_move_and_fields(temp_work, sandbox, sandbox_statuses):
    work_id = temp_work["id"]
    todo, done = sandbox_statuses

    res_time = tools_work.lenza_work_set_time(
        work_id, date_start="2026-12-20", date_end="2026-12-25",
    )
    assert res_time["date_start"] and res_time["date_end"]

    tools_work.lenza_work_move(work_id, sandbox, done)
    assert tools_work.lenza_work_get(work_id)["status_id"] == done
    tools_work.lenza_work_move(work_id, sandbox, todo)

    assert tools_work.lenza_work_archive(work_id)["archived"] is True
    assert tools_work.lenza_work_archive(work_id, restore=True)["archived"] is False

    added = tools_work.lenza_work_add_project_field(
        sandbox, "MCP автополе", "TEXT", is_required=False,
    )
    field_id = added.get("id")
    assert field_id
    fields = tools_work.lenza_work_get_project_fields(sandbox)
    assert any(f.get("id") == field_id for f in fields)
    tools_work.lenza_work_edit_project_field(field_id, title="MCP автополе 2")
