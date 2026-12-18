"""Проекты и задачи (Work): нормализация карточек, фильтры, события.

Закрепляет отличия раздела Work от сообщений: id — integer, время в
секундах, массивы в query — CSV, type у ленты событий обязателен.
"""

import pytest

from lenza import client, tools_work


@pytest.fixture
def api(monkeypatch):
    calls = []
    responses = {}

    def make(method):
        def fn(path, body=None, params=None):
            calls.append((method, path, body or params))
            return responses.get((method, path), {})
        return fn

    for verb in ("get", "post", "delete", "put"):
        monkeypatch.setattr(client, verb, make(verb.upper()))

    def request(method, path, *, params=None, json_body=None, data=None,
                files=None, retries=None):
        calls.append((method, path, params or json_body))
        return responses.get((method, path), {})

    monkeypatch.setattr(client, "request", request)
    monkeypatch.setattr(tools_work, "user_names",
                        lambda hashes: {h: f"Имя-{h}" for h in hashes})
    return calls, responses


WORK = {
    "id": 61425, "space_id": 260352, "project_id": 264932,
    "thread_hash": "8da99a4a", "created_at": 1784703121,
    "created_by": "U1", "updated_at": 1784703121, "number": 1,
    "short_link": "684HAf", "description": "", "parent_id": "",
    "content": "Сделать отчёт", "priority": 1, "status_id": 539447,
    "status_title": "Todo", "deadline": None,
    "users": [{"user_hash": "U2"}], "followers": ["U1"],
    "tags": [{"id": 2328, "title": "mcp-probe"}],
    "count_file": 2,
    "checklist": [{"id": 1, "finish": 1784703122}, {"id": 2, "finish": ""}],
    "is_deleted": False,
}


def test_slim_work_normalizes_card():
    out = tools_work._slim_work(WORK, {"U1": "Анна", "U2": "Борис"})
    assert out["id"] == 61425
    assert out["title"] == "Сделать отчёт"
    assert out["status"] == "Todo"
    # секунды -> ISO (не микросекунды, как у сообщений)
    assert out["created"].startswith("2026-07-22T")
    assert out["deadline"] is None
    assert out["created_by"] == {"hash": "U1", "name": "Анна"}
    assert out["executors"] == [{"hash": "U2", "name": "Борис"}]
    assert out["followers"] == [{"hash": "U1", "name": "Анна"}]
    assert out["tags"] == [{"id": 2328, "title": "mcp-probe"}]
    assert out["checklist"]["total"] == 2
    assert out["checklist"]["done"] == 1
    assert out["count_file"] == 2
    assert out["thread_hash"] == "8da99a4a"


def test_slim_work_omits_empty_optional_fields():
    bare = {"id": 1, "content": "x", "status_id": 2, "created_at": 0}
    out = tools_work._slim_work(bare)
    assert "tags" not in out and "checklist" not in out
    assert "parent_id" not in out and "description" not in out
    assert out["created"] is None


def test_csv_joins_and_skips_empty():
    assert tools_work._csv([1, 2, 3]) == "1,2,3"
    assert tools_work._csv(["a"]) == "a"
    assert tools_work._csv([]) is None
    assert tools_work._csv(None) is None


def test_list_spaces_shapes_projects_and_statuses(api):
    _, resp = api
    resp[("GET", "/work/list")] = {"item": [{
        "id": 260352, "title": "Shared Projects", "is_system": True,
        "project": [{
            "id": 264932, "title": "Тест", "count": 1, "type": "DEFAULT",
            "status": {
                "active": [{"id": 539447, "title": "Todo"}],
                "closed": [{"id": 539448, "title": "Complete"}],
            },
        }],
    }]}
    out = tools_work.lenza_work_list_spaces()
    assert out[0]["id"] == 260352
    proj = out[0]["projects"][0]
    assert proj["statuses"]["active"] == [{"id": 539447, "title": "Todo"}]
    assert proj["statuses"]["closed"][0]["title"] == "Complete"


def test_work_list_builds_filters_and_csv(api):
    calls, resp = api
    resp[("GET", "/work/works")] = {"item": [WORK]}
    out = tools_work.lenza_work_list(
        project_id=264932, status_ids=[539447, 539449], priority=2,
        user_hashes=["U1", "U2"], tag_ids=[2328], search="отчёт",
        sort="deadline", sort_type="desc", my_assigned=True,
        view_closed=True, limit=500)
    params = calls[0][2]
    # массивы — CSV (explode: false), не повтором параметра
    assert params["status_id"] == "539447,539449"
    assert params["filter_user"] == "U1,U2"
    assert params["filter_tag"] == "2328"
    assert params["filter_content"] == "отчёт"
    assert params["my_assigned"] == "true"
    assert params["view_closed"] == "true"
    # limit зажат потолком спеки 100
    assert params["limit"] == 100
    assert out[0]["title"] == "Сделать отчёт"
    # имена резолвятся пакетно
    assert out[0]["created_by"]["name"] == "Имя-U1"


def test_work_list_rejects_unknown_sort(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_list(project_id=1, sort="magic")


def test_work_get_resolves_names(api):
    _, resp = api
    resp[("GET", "/work/work/61425")] = WORK
    out = tools_work.lenza_work_get(61425)
    assert out["created_by"] == {"hash": "U1", "name": "Имя-U1"}
    assert out["executors"][0]["name"] == "Имя-U2"


def test_work_get_by_link(api):
    calls, resp = api
    resp[("GET", "/work/work/link")] = WORK
    out = tools_work.lenza_work_get_by_link("684HAf")
    assert calls[0][2] == {"link": "684HAf"}
    assert out["id"] == 61425


def test_my_works_type_and_groups_normalized(api):
    calls, resp = api
    resp[("GET", "/work.getWorskAssignedToMe")] = {
        "settings": {"todo": {}},
        "groups": {"active": [WORK]},
    }
    out = tools_work.lenza_work_my("todo", sort="priority")
    assert calls[0][2]["type"] == "todo"
    assert calls[0][2]["sort_field"] == "priority"
    # задача внутри вложенной структуры нормализована
    assert out["groups"]["active"][0]["title"] == "Сделать отчёт"
    # служебные dict'ы без полей задачи не тронуты
    assert out["settings"] == {"todo": {}}


def test_my_works_rejects_bad_type(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_my("someday")


def test_list_tabs_slims_settings(api):
    _, resp = api
    resp[("GET", "/work/tab")] = [{
        "id": "cc40", "title": "List", "type": "list", "is_private": 0,
        "order": "500.0", "options": {"settings": {"priority": True}},
    }]
    out = tools_work.lenza_work_list_tabs(project_id=264932)
    assert out == [{"id": "cc40", "title": "List", "type": "list",
                    "is_private": 0, "order": "500.0"}]


def test_events_requires_known_type(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_events("everything")


def test_events_type_uppercased_and_times_iso(api):
    calls, resp = api
    resp[("GET", "/work/event/group")] = {
        "item": [{"id": 1, "created_at": 1785345445}]}
    out = tools_work.lenza_work_events("new", only_mention=True, limit=500)
    params = calls[0][2]
    assert params["type"] == "NEW"
    assert params["filter_mention"] == "true"
    assert params["limit"] == 100
    assert out["item"][0]["created_at"].startswith("2026-07-29T")


def test_event_count_passthrough(api):
    _, resp = api
    resp[("GET", "/work/event/group/count")] = {"new": 3, "snooze": 1}
    assert tools_work.lenza_work_event_count() == {"new": 3, "snooze": 1}


def test_history_normalizes_times(api):
    _, resp = api
    resp[("GET", "/work/event/group/work/61425/list")] = {
        "item": [{"type": "ADD", "created_at": 1785345445}]}
    out = tools_work.lenza_work_history(61425)
    assert out[0]["type"] == "ADD"
    assert out[0]["created_at"].startswith("2026-07-29T")


def test_get_project_normalizes_times_and_users(api):
    _, resp = api
    resp[("GET", "/work/project/264932")] = {
        "id": 264932, "title": "Тест", "created_at": 1784703073,
        "updated_at": 1784703121,
        "users": [{"user_hash": "U1", "role": ["owner"]}],
    }
    out = tools_work.lenza_work_get_project(264932)
    assert out["created_at"].startswith("2026-07-")
    assert out["users"] == [{"hash": "U1", "name": "Имя-U1",
                             "role": ["owner"]}]


# ---------- Write: задачи ----------


def test_create_work_sends_required_and_optional(api):
    calls, resp = api
    resp[("POST", "/work.addWork")] = 61560
    resp[("GET", "/work/work/61560")] = WORK
    out = tools_work.lenza_work_create(
        264932, "Новая", 539447, description="описание", priority=3,
        deadline="2026-08-01T18:00", executor_hashes=["U1", "U2"],
        follower_hashes=["U3"])
    params = calls[0][2]
    assert params["project_id"] == 264932
    assert params["content"] == "Новая"
    assert params["status_id"] == 539447
    assert params["priority"] == 3
    assert isinstance(params["deadline"], int)  # ISO -> секунды
    assert params["users"] == "U1,U2"
    assert params["followers"] == "U3"
    # вернулась нормализованная карточка новой задачи
    assert out["id"] == 61425


def test_create_work_rejects_empty_title(api):
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_work.lenza_work_create(1, "  ", 2)


def test_deadline_parses_iso_and_rejects_garbage(api):
    assert tools_work._parse_deadline(1785434262) == 1785434262
    assert tools_work._parse_deadline(None) is None
    assert isinstance(tools_work._parse_deadline("2026-08-01"), int)
    with pytest.raises(client.LenzaError, match="не распознан"):
        tools_work._parse_deadline("послезавтра")


def test_update_work_requires_any_field(api):
    with pytest.raises(client.LenzaError, match="Нечего менять"):
        tools_work.lenza_work_update(1)


def test_update_work_sends_content(api):
    calls, resp = api
    resp[("GET", "/work/work/1")] = WORK
    tools_work.lenza_work_update(1, title="Новое название")
    assert ("POST", "/work.editWork",
            {"id": 1, "content": "Новое название"}) in calls


def test_add_comment_uses_thread(api, monkeypatch):
    calls, resp = api
    resp[("GET", "/work/work/61425")] = {"thread_hash": "T1"}
    sent = {}
    monkeypatch.setattr(tools_work.tools_write, "_send",
                        lambda chat, content: sent.update(chat=chat) or {"ok": 1})
    out = tools_work.lenza_work_add_comment(61425, "привет")
    assert sent["chat"] == "T1"
    assert out == {"work_id": 61425, "thread_hash": "T1", "sent": True}


def test_add_comment_without_thread_fails(api):
    _, resp = api
    resp[("GET", "/work/work/1")] = {"id": 1}
    with pytest.raises(client.LenzaError, match="thread_hash"):
        tools_work.lenza_work_add_comment(1, "текст")


def test_set_status_csv_and_result(api):
    calls, resp = api
    resp[("PUT", "/work/item/status")] = {"61557": {"539448": True}}
    out = tools_work.lenza_work_set_status([61557, 61558], 539448)
    assert calls[0][2] == {"works": "61557,61558", "status": 539448}
    assert out == {"updated": [61557, 61558]}


def test_item_errors_inside_200_raise(api):
    _, resp = api
    resp[("DELETE", "/work/item/delete")] = {
        "61557": {"errCode": "WORK_0051", "errMsg": "not access work"}}
    with pytest.raises(client.LenzaError, match="WORK_0051"):
        tools_work.lenza_work_delete([61557])


def test_set_priority_validates_range(api):
    with pytest.raises(client.LenzaError, match="0-6"):
        tools_work.lenza_work_set_priority([1], 9)


def test_set_deadline_none_clears(api):
    calls, _ = api
    tools_work.lenza_work_set_deadline([1], None)
    assert calls[0][2] == {"works": "1", "deadline": None}


def test_executors_add_and_remove_verbs(api):
    calls, _ = api
    tools_work.lenza_work_set_executors([1], ["U1"], "add")
    tools_work.lenza_work_set_executors([1], ["U1"], "remove")
    assert ("POST", "/work/item/executor",
            {"works": "1", "users": "U1"}) in calls
    assert ("DELETE", "/work/item/executor",
            {"works": "1", "users": "U1"}) in calls


def test_executors_reject_unknown_action(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_set_executors([1], ["U1"], "replace")


def test_tags_set_and_create(api):
    calls, resp = api
    resp[("POST", "/work.addTag")] = {"id": 2328, "title": "t",
                                      "color_name": "blue_3"}
    tools_work.lenza_work_set_tags([1], [2328], "add")
    assert ("POST", "/work/item/tag",
            {"works": "1", "tags": "2328"}) in calls
    out = tools_work.lenza_work_create_tag(264932, "t", "blue_1")
    assert out == {"id": 2328, "title": "t", "color": "blue_3"}


def test_delete_tag(api):
    calls, _ = api
    tools_work.lenza_work_delete_tag(2328)
    assert ("DELETE", "/work.delTag", {"id": 2328}) in calls


def test_add_checklist(api):
    calls, resp = api
    resp[("POST", "/work.addChecklist")] = 4882
    out = tools_work.lenza_work_add_checklist(61425, "пункт")
    assert calls[0][2] == {"work_id": 61425, "content": "пункт"}
    assert out["checklist_id"] == 4882


def test_restore_uses_put(api):
    calls, _ = api
    tools_work.lenza_work_restore([61557])
    assert ("PUT", "/work/item/restore", {"works": "61557"}) in calls


def test_attach_file_verbs(api):
    calls, _ = api
    tools_work.lenza_work_attach_file(61425, "F1", "add")
    tools_work.lenza_work_attach_file(61425, "F1", "remove")
    assert ("POST", "/work/61425/file/F1", None) in calls
    assert ("DELETE", "/work/61425/file/F1", None) in calls


# ---------- Write: проекты и события ----------


def test_create_project(api):
    calls, resp = api
    resp[("POST", "/work.addProject")] = 777
    out = tools_work.lenza_work_create_project(260352, "Новый проект")
    assert calls[0][2] == {"space_id": 260352, "title": "Новый проект"}
    assert out == {"id": 777}


def test_copy_project_flags(api):
    calls, _ = api
    tools_work.lenza_work_copy_project(264932, with_tags=True,
                                       with_statuses=True)
    assert calls[0] == ("POST", "/work/project/264932/copy",
                        {"tag": "true", "status": "true"})


def test_set_user_access_warns_private(api):
    calls, _ = api
    u = "06389d9e-5693-4f34-8862-c14dee9ca2fa"
    out = tools_work.lenza_work_set_user_access(264932, u, "manager")
    assert calls[0][1] == f"/work/project/264932/access/user/{u}"
    assert calls[0][2] == {"type": "MANAGER"}
    assert out["now_private"] is True


def test_set_user_access_validates(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_set_user_access(1, "U1", "godmode")


def test_delete_project(api):
    calls, _ = api
    tools_work.lenza_work_delete_project(777)
    assert ("DELETE", "/work.delProject", {"id": 777}) in calls


def test_add_status_builds_json(api):
    calls, _ = api
    tools_work.lenza_work_add_status(264932, "В работе", "active", "green_2")
    import json as j
    params = calls[0][2]
    assert params["project_id"] == 264932
    sent = j.loads(params["status"])
    assert sent[0]["title"] == "В работе"
    assert sent[0]["status"] == "active"


def test_delete_status_with_move(api):
    calls, _ = api
    tools_work.lenza_work_delete_status(539449, move_to_status_id=539447)
    assert ("DELETE", "/work.delStatus",
            {"id": 539449, "status_id": 539447}) in calls


UUID1 = "06389d9e-5693-4f34-8862-c14dee9ca2fa"
UUID2 = "754d1d90-16cd-400b-b4d3-ea311b89dcc4"

PROJECT_CARD = {
    "id": 264932,
    "users": [{"user_hash": UUID1, "role": ["owner"]}],
    "status": {"active": [{"id": 539763, "title": "Todo"}],
               "closed": [{"id": 539764, "title": "Complete"}]},
}


def test_add_project_users_merges_current(api):
    calls, responses = api
    responses[("GET", "/work/project/264932")] = PROJECT_CARD
    out = tools_work.lenza_work_add_project_users(264932, [UUID2], "user")
    assert out["added"] == [UUID2]
    put = next(c for c in calls if c[1] == "/work.editProject")
    import json as j
    sent = j.loads(put[2]["users"])
    # владелец сохранён, новый — user; список заменяется целиком
    assert {"id": UUID1, "owner": True} in sent
    assert {"id": UUID2, "user": True} in sent


def test_add_project_users_skips_existing(api):
    _, responses = api
    responses[("GET", "/work/project/264932")] = PROJECT_CARD
    out = tools_work.lenza_work_add_project_users(264932, [UUID1])
    assert out["added"] == []


def test_add_project_users_validates(api):
    with pytest.raises(client.LenzaError, match="UUID"):
        tools_work.lenza_work_add_project_users(1, ["U1"])
    with pytest.raises(client.LenzaError, match="role"):
        tools_work.lenza_work_add_project_users(1, [UUID1], "godmode")


def test_remove_project_users(api):
    calls, _ = api
    out = tools_work.lenza_work_remove_project_users(264932, [UUID1, UUID2])
    assert out["removed"] == [UUID1, UUID2]
    assert ("DELETE", "/work.deleteProjectUser",
            {"project_id": 264932, "user_id": UUID1}) in calls


def test_add_status_saves_order(api):
    calls, responses = api
    responses[("GET", "/work/project/264932")] = PROJECT_CARD
    tools_work.lenza_work_add_status(264932, "В работе", "active", "green_2")
    save = next(c for c in calls if c[1] == "/work.saveStatus")
    assert save[2]["active"] == "539763"
    assert save[2]["closed"] == "539764"


def test_edit_status_sends_title_and_color(api):
    calls, _ = api
    tools_work.lenza_work_edit_status(539780, "Бэклог", "blue_1")
    assert ("PUT", "/work.editStatus",
            {"id": 539780, "title": "Бэклог", "color_name": "blue_1"}) in calls


def test_edit_status_requires_something_to_change(api):
    with pytest.raises(client.LenzaError, match="Нечего менять"):
        tools_work.lenza_work_edit_status(539780)
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_work.lenza_work_edit_status(539780, "  ")


def test_checklist_done_toggle(api):
    calls, _ = api
    tools_work.lenza_work_set_checklist_done(4894)
    tools_work.lenza_work_set_checklist_done(4894, False)
    assert ("PUT", "/work.editCheckListStatus",
            {"id": 4894, "finish": "true"}) in calls
    assert ("PUT", "/work.editCheckListStatus",
            {"id": 4894, "finish": "false"}) in calls


def test_checklist_update_and_delete(api):
    calls, _ = api
    tools_work.lenza_work_update_checklist(4894, "новый текст")
    tools_work.lenza_work_delete_checklist(4894)
    assert ("PUT", "/work.editCheckList",
            {"id": 4894, "content": "новый текст"}) in calls
    assert ("DELETE", "/work.delCheckList", {"id": 4894}) in calls
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_work.lenza_work_update_checklist(4894, "")
    with pytest.raises(client.LenzaError, match="Нечего менять"):
        tools_work.lenza_work_update_checklist(4894)


def test_checklist_executor_assign_and_unassign(api):
    calls, _ = api
    tools_work.lenza_work_update_checklist(4897, user_hash=UUID1)
    tools_work.lenza_work_update_checklist(4897, unassign=True)
    assert ("PUT", "/work.editCheckList",
            {"id": 4897, "user_id": UUID1}) in calls
    # снятие: сервер ждёт строку null плюс флаг user_delete
    assert ("PUT", "/work.editCheckList",
            {"id": 4897, "user_id": "null", "user_delete": "true"}) in calls
    with pytest.raises(client.LenzaError, match="UUID"):
        tools_work.lenza_work_update_checklist(4897, user_hash="U1")


@pytest.mark.parametrize("field", ["user", "user_hash"])
def test_slim_work_shows_checklist_executor(field):
    """Карточка задачи зовёт поле `user`, /work.getCheckListId — `user_hash`."""
    w = dict(WORK, checklist=[{"id": 1, "finish": "", "content": "пункт",
                               field: "U2"}])
    out = tools_work._slim_work(w, {"U2": "Борис"})
    assert out["checklist"]["items"][0]["executor"] == {"hash": "U2",
                                                       "name": "Борис"}


def test_slim_work_exposes_checklist_item_ids():
    """Без id пункта галочку не поставить — карточка обязана их отдавать."""
    out = tools_work._slim_work(WORK, {})
    assert out["checklist"]["items"] == [
        {"id": 1, "content": None, "done": True},
        {"id": 2, "content": None, "done": False},
    ]


def test_add_status_rolls_back_when_save_order_fails(monkeypatch, api):
    """Колонка без saveStatus не видна в GUI — при сбое её надо убрать."""
    calls, responses = api
    responses[("POST", "/work/status")] = [
        {"title": "В работе", "tmp_key": "mcp", "id": 539765}]

    def boom(project_id):
        raise client.LenzaError("сеть отвалилась")

    monkeypatch.setattr(tools_work, "_save_status_order", boom)
    with pytest.raises(client.LenzaError, match="сеть"):
        tools_work.lenza_work_add_status(264932, "В работе")
    assert ("DELETE", "/work.delStatus", {"id": 539765}) in calls


def test_mark_event_actions(api):
    calls, _ = api
    tools_work.lenza_work_mark_event("E1", "read")
    tools_work.lenza_work_mark_event("E1", "unread")
    tools_work.lenza_work_mark_event("E1", "snooze", snooze_until=1785)
    tools_work.lenza_work_mark_event("E1", "delete")
    assert ("POST", "/work/event/group/work/E1/read", None) in calls
    assert ("DELETE", "/work/event/group/work/E1/read", None) in calls
    assert ("POST", "/work/event/group/work/E1/snooze",
            {"value": 1785}) in calls
    assert ("POST", "/work/event/group/work/E1/delete", None) in calls


def test_mark_event_snooze_requires_time(api):
    with pytest.raises(client.LenzaError, match="snooze_until"):
        tools_work.lenza_work_mark_event("E1", "snooze")
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_mark_event("E1", "pin")


def test_export_project_returns_csv(api, monkeypatch):
    csv_text = "id;content\n61425;Сделать отчёт\n"
    monkeypatch.setattr(client, "request",
                        lambda m, p, **kw: csv_text)
    out = tools_work.lenza_work_export_project(264932)
    assert out["rows"] == 1
    assert out["csv"].startswith("id;")


def test_export_project_saves_file(api, monkeypatch, tmp_path):
    monkeypatch.setattr(client, "request",
                        lambda m, p, **kw: "id;content\n1;x\n")
    target = tmp_path / "export.csv"
    out = tools_work.lenza_work_export_project(264932, str(target))
    assert out == {"saved": str(target), "rows": 1}
    assert target.read_text(encoding="utf-8-sig").startswith("id;")


# ---------- Валидация идентификаторов и путей ----------


def test_path_id_rejects_separators():
    assert tools_work._path_id("abc123") == "abc123"
    for bad in ("a/b", "..", "a" + chr(92) + "b", "", None):
        with pytest.raises(client.LenzaError, match="Недопустимый"):
            tools_work._path_id(bad, "id")


def test_set_user_access_requires_uuid(api):
    with pytest.raises(client.LenzaError, match="UUID"):
        tools_work.lenza_work_set_user_access(1, "../../etc", "USER")


def test_mark_event_rejects_path_injection(api):
    with pytest.raises(client.LenzaError, match="Недопустимый"):
        tools_work.lenza_work_mark_event("../admin", "read")


def test_attach_file_rejects_path_injection(api):
    with pytest.raises(client.LenzaError, match="Недопустимый"):
        tools_work.lenza_work_attach_file(1, "../secret", "add")


def test_export_requires_existing_folder(api, monkeypatch, tmp_path):
    monkeypatch.setattr(client, "request", lambda m, p, **kw: "id\n1\n")
    with pytest.raises(client.LenzaError, match="Папка не существует"):
        tools_work.lenza_work_export_project(
            264932, str(tmp_path / "нет" / "такой" / "x.csv"))


# ---------- Новые операции Work (v1.4.0) ----------


def test_save_status_order_falls_back_when_no_closed_columns(api):
    import json as j

    calls, responses = api
    responses[("GET", "/work/project/264932")] = {
        "id": 264932,
        "status": {
            "active": [
                {"id": 10, "title": "Бэклог", "color": "blue_1"},
                {"id": 11, "title": "В работе"},
            ],
            "closed": [],
        },
    }
    tools_work._save_status_order(264932)
    assert not any(c[1] == "/work.saveStatus" for c in calls)
    put = next(c for c in calls if c == (
        "PUT", "/work/status", calls[1][2]
    ))
    sent = j.loads(put[2]["status"])
    assert sent == [
        {"id": 10, "title": "Бэклог", "status": "active",
         "position": 0, "color": "blue_1"},
        {"id": 11, "title": "В работе", "status": "active", "position": 1},
    ]


def test_work_move_and_archive(api):
    calls, _ = api
    out = tools_work.lenza_work_move(61425, 265093, 539777)
    assert out == {"work_id": 61425, "project_id": 265093, "status_id": 539777}
    assert ("PUT", "/work.moveWork",
            {"id": 61425, "project_id": 265093, "status_id": 539777}) in calls

    out_arch = tools_work.lenza_work_archive(61425)
    out_rest = tools_work.lenza_work_archive(61425, restore=True)
    assert out_arch == {"work_id": 61425, "archived": True}
    assert out_rest == {"work_id": 61425, "archived": False}
    assert ("PUT", "/work.setWorkArchive", {"id": 61425}) in calls
    assert ("PUT", "/work.setWorkUnArchive", {"id": 61425}) in calls


def test_work_set_time(api):
    calls, _ = api
    out = tools_work.lenza_work_set_time(
        61425, date_start="2026-12-20", date_end=1797984000,
        with_start_time=True,
    )
    assert out["work_id"] == 61425
    assert out["date_end"] == 1797984000
    call = next(c for c in calls if c[1] == "/work.setTime")
    assert call[2]["date_start_time"] == "true"
    assert call[2]["date_end_time"] == "false"

    with pytest.raises(client.LenzaError, match="Задайте"):
        tools_work.lenza_work_set_time(61425)


def test_work_project_fields_crud(api):
    calls, responses = api
    responses[("GET", "/work.getProjectField")] = [
        {"id": "F1", "title": "Бюджет", "type": "MONEY"}
    ]
    responses[("POST", "/work.addProjectField")] = "F2"
    fields = tools_work.lenza_work_get_project_fields(264932)
    assert fields[0]["id"] == "F1"

    added = tools_work.lenza_work_add_project_field(
        264932, "Сумма", "money", is_required=True,
        range_min=0, range_max=1000, money_code="rub",
    )
    assert added == {"id": "F2"}
    add_call = next(c for c in calls if c[1] == "/work.addProjectField")
    assert add_call[2]["type"] == "MONEY"
    assert add_call[2]["is_required"] == "true"
    assert add_call[2]["money_code"] == "RUB"

    tools_work.lenza_work_edit_project_field("F2", title="Итог", is_required=False)
    assert ("PUT", "/work.setProjectField",
            {"id": "F2", "title": "Итог", "is_required": "false"}) in calls

    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_work.lenza_work_add_project_field(264932, "Поле", "BAD_TYPE")
    with pytest.raises(client.LenzaError, match="Нечего менять"):
        tools_work.lenza_work_edit_project_field("F2")


def test_work_delete_verifies_after_post_commit_500(api, monkeypatch):
    def req(method, path, *, params=None, retries=None, **kw):
        assert retries == 1
        raise client.LenzaError("OTHER_0001 [DELETE /work/item/delete]: The request failed")

    def fake_get(path, params=None):
        raise client.LenzaError("0 [GET /work/work/61557]: not found work")

    monkeypatch.setattr(client, "request", req)
    monkeypatch.setattr(client, "get", fake_get)
    assert tools_work.lenza_work_delete([61557]) == {"updated": [61557]}


def test_work_delete_reraises_500_if_still_exists(api, monkeypatch):
    def req(method, path, *, params=None, retries=None, **kw):
        raise client.LenzaError("HTTP 500 [DELETE /work/item/delete]: fail")

    monkeypatch.setattr(client, "request", req)
    monkeypatch.setattr(client, "get", lambda path, params=None: {"id": 61557})
    with pytest.raises(client.LenzaError, match="HTTP 500"):
        tools_work.lenza_work_delete([61557])


def test_work_restore_verifies_after_post_commit_500(api, monkeypatch):
    def req(method, path, *, params=None, retries=None, **kw):
        assert retries == 1
        raise client.LenzaError("OTHER_0001 [PUT /work/item/restore]: The request failed")

    monkeypatch.setattr(client, "request", req)
    monkeypatch.setattr(client, "get", lambda path, params=None: {"id": 61557})
    assert tools_work.lenza_work_restore([61557]) == {"updated": [61557]}
