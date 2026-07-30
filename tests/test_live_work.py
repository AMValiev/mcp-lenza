"""Живые проверки инструментов Work (проекты/задачи) против настоящего API.

Из обычного прогона исключены маркером `live`. Запуск вручную:

    pytest -m live tests/test_live_work.py

Границы записи (заданы владельцем проекта): все операции только в проекте
SANDBOX_PROJECT («Тест», спейс «Shared Projects»). Каждый тест убирает за
собой то, что создал; неудачная уборка — предупреждение, а не молчание.
"""

import warnings

import pytest

from lenza import client, config, tools_work

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not config.TOKEN,
                       reason="нет токена: задайте LENZA_TOKEN или config.json"),
]

# Проект-песочница, выделенный под тесты Work (вторая инкарнация:
# первую, 264932, удалил сторонний QA-агент 2026-07-30).
SANDBOX_PROJECT = 265092
SANDBOX_SPACE = 260352
# Арсен — единственный внешний человек, которого разрешено добавлять в тесты
ARSEN = "06389d9e-5693-4f34-8862-c14dee9ca2fa"
# Колонки проекта на момент написания тестов; берутся живьём из списка спейсов
_first_status = None


def _guard(project_id):
    if project_id != SANDBOX_PROJECT:
        raise AssertionError(
            f"запись разрешена только в проект-песочницу {SANDBOX_PROJECT}, "
            f"не в {project_id}")


@pytest.fixture(scope="module")
def sandbox_statuses():
    """Первая активная и первая закрытая колонка песочницы — живьём."""
    spaces = tools_work.lenza_work_list_spaces()
    for sp in spaces:
        for p in sp["projects"]:
            if p["id"] == SANDBOX_PROJECT:
                active = p["statuses"]["active"]
                closed = p["statuses"]["closed"]
                assert active and closed, "в песочнице нет колонок статусов"
                return active[0]["id"], closed[0]["id"]
    raise AssertionError(f"проект-песочница {SANDBOX_PROJECT} не найден")


@pytest.fixture
def temp_work(sandbox_statuses):
    """Задача в песочнице на время теста; гарантированно удаляется после."""
    _guard(SANDBOX_PROJECT)
    status_id, _ = sandbox_statuses
    card = tools_work.lenza_work_create(SANDBOX_PROJECT, "MCP автотест",
                                        status_id)
    work_id = card["id"]
    yield card
    try:
        tools_work.lenza_work_delete([work_id])
    except client.LenzaError as e:
        warnings.warn(f"не удалось удалить задачу {work_id}: {e}",
                      stacklevel=1)


def test_list_spaces_contains_sandbox():
    spaces = tools_work.lenza_work_list_spaces()
    ids = [p["id"] for sp in spaces for p in sp["projects"]]
    assert SANDBOX_PROJECT in ids


def test_get_project_sandbox():
    p = tools_work.lenza_work_get_project(SANDBOX_PROJECT)
    assert p["id"] == SANDBOX_PROJECT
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


def test_work_tag_cycle(temp_work):
    work_id = temp_work["id"]
    tag = tools_work.lenza_work_create_tag(SANDBOX_PROJECT, "mcp-автотест")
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


def test_work_checklist_and_subtask(temp_work, sandbox_statuses):
    work_id = temp_work["id"]
    status_id, _ = sandbox_statuses

    res = tools_work.lenza_work_add_checklist(work_id, "пункт автотеста")
    assert res["checklist_id"]
    card = tools_work.lenza_work_get(work_id)
    assert card["checklist"] == {"total": 1, "done": 0}

    sub = tools_work.lenza_work_create(SANDBOX_PROJECT, "подзадача автотеста",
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


def test_status_column_cycle(sandbox_statuses):
    _guard(SANDBOX_PROJECT)
    todo, _ = sandbox_statuses
    res = tools_work.lenza_work_add_status(SANDBOX_PROJECT, "MCP автотест",
                                           "active", "blue_1")
    new_id = res["result"][0]["id"]
    try:
        spaces = tools_work.lenza_work_list_spaces()
        titles = [s["title"] for sp in spaces for p in sp["projects"]
                  if p["id"] == SANDBOX_PROJECT
                  for s in p["statuses"]["active"]]
        assert "MCP автотест" in titles
        # saveStatus внутри add_status: колонка видна на доске (order > 0)
        card = client.get(f"/work/project/{SANDBOX_PROJECT}")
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


def test_export_csv(temp_work):
    # экспорт пустого проекта отдаёт пустое тело — с задачей есть заголовок
    out = tools_work.lenza_work_export_project(SANDBOX_PROJECT)
    assert out["csv"].startswith("id;number;")
    assert out["rows"] >= 1


def test_project_member_cycle():
    """editProject + deleteProjectUser: добавить Арсена и убрать обратно."""
    _guard(SANDBOX_PROJECT)
    out = tools_work.lenza_work_add_project_users(SANDBOX_PROJECT, [ARSEN])
    assert out["added"] == [ARSEN]
    try:
        card = client.get(f"/work/project/{SANDBOX_PROJECT}")
        hashes = {u.get("user_hash") for u in card.get("users") or []}
        assert ARSEN in hashes
    finally:
        out = tools_work.lenza_work_remove_project_users(SANDBOX_PROJECT,
                                                         [ARSEN])
        assert out["removed"] == [ARSEN]
    card = client.get(f"/work/project/{SANDBOX_PROJECT}")
    hashes = {u.get("user_hash") for u in card.get("users") or []}
    assert ARSEN not in hashes


def test_events_and_my_readable():
    # лента и «мои задачи» отвечают без ошибок (наполнение не гарантируем)
    assert "new" in tools_work.lenza_work_event_count()
    events = tools_work.lenza_work_events("NEW", limit=5)
    assert "item" in events
    my = tools_work.lenza_work_my("todo")
    assert isinstance(my, dict)
    tabs = tools_work.lenza_work_list_tabs(project_id=SANDBOX_PROJECT)
    assert tabs and tabs[0]["id"]
