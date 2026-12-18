"""Инструменты по отдельным сообщениям: закреп, отложенные, реакции, правки.

Ключевые особенности API, которые тут закреплены: отложенное сообщение
идентифицируется полем `id` (не `hash`), список всех реакций отдельной
ручкой не отдаётся, а правки внутри одной секунды получают одинаковый
`created_at` — поэтому порядок истории берётся как есть.
"""

import pytest

from lenza import client, tools_messages


def _content(text):
    return f'{{"text": "{text}", "entities": [], "version": 2}}'


@pytest.fixture
def api(monkeypatch):
    """Записывает вызовы и отдаёт заранее заданные ответы по (метод, путь)."""
    calls = []
    responses = {}

    def make(method):
        def fn(path, body=None, params=None):
            calls.append((method, path, body or params))
            return responses.get((method, path), {})
        return fn

    for verb in ("get", "post", "delete", "put", "patch"):
        monkeypatch.setattr(client, verb, make(verb.upper()))
    return calls, responses


def test_pin_and_unpin_use_expected_verbs(api):
    calls, _ = api
    tools_messages.lenza_pin_message("M1")
    tools_messages.lenza_unpin_message("M1")
    assert calls == [("POST", "/message/M1/pin", None),
                     ("DELETE", "/message/M1/pin", None)]


def test_reactions_ask_per_emoji_from_message(api):
    calls, resp = api
    resp[("GET", "/message/M1")] = {
        "item": {"hash": "M1", "reactions": {"1f44d": {"count": 1}}}}
    resp[("GET", "/message/M1/reaction")] = {
        "items": [{"hash": "U1", "nickname": "Айрат", "created_at": 1785000000}]}
    out = tools_messages.lenza_get_reactions("M1")
    assert out == [{"emoji": "1f44d", "count": 1,
                    "users": [{"name": "Айрат", "user_hash": "U1",
                               "at": "2026-07-25T17:20:00+00:00"}]}]
    assert ("GET", "/message/M1/reaction", {"name": "1f44d"}) in calls


def test_reactions_empty_without_any(api):
    _, resp = api
    resp[("GET", "/message/M1")] = {"item": {"hash": "M1"}}
    assert tools_messages.lenza_get_reactions("M1") == []


def test_reactions_survive_race_on_removal(api, monkeypatch):
    """Реакцию сняли между чтением сообщения и запросом списка."""
    _, resp = api
    resp[("GET", "/message/M1")] = {
        "item": {"hash": "M1", "reactions": {"1f44d": 1, "2764": 1}}}

    real_get = client.get

    def flaky(path, params=None):
        if path.endswith("/reaction") and params.get("name") == "1f44d":
            raise client.LenzaError("MESSAGE_0060: not found")
        return real_get(path, params)

    monkeypatch.setattr(client, "get", flaky)
    out = tools_messages.lenza_get_reactions("M1")
    assert [r["emoji"] for r in out] == ["2764"]


def test_history_keeps_api_order(api):
    """Правки в одной секунде имеют равный created_at — сортировать нельзя."""
    _, resp = api
    resp[("GET", "/message/M1/history")] = {"item": [
        {"created_at": 1785000000, "message": _content("первая")},
        {"created_at": 1785000000, "message": _content("вторая")},
        {"created_at": 1785000000, "message": _content("третья")},
    ]}
    out = tools_messages.lenza_get_message_history("M1")
    assert [v["text"] for v in out] == ["первая", "вторая", "третья"]


def test_history_empty_when_not_edited(api):
    _, resp = api
    resp[("GET", "/message/M1/history")] = {"item": []}
    assert tools_messages.lenza_get_message_history("M1") == []


def test_schedule_returns_id_not_hash(api):
    """У отложенного нет поля hash — идентификатор лежит в id."""
    calls, resp = api
    resp[("POST", "/message/scheduled")] = {
        "id": "S1", "send_at": 1785086752, "message": _content("потом")}
    out = tools_messages.lenza_schedule_message("CH", "потом", 1785086752)
    assert out["scheduled_hash"] == "S1"
    assert out["text"] == "потом"
    assert out["send_at"] == "2026-07-26T17:25:52+00:00"
    body = calls[0][2]
    assert body["subject_hash"] == "CH"
    assert body["send_at"] == 1785086752


def test_scheduled_list_sorted_by_send_time(api):
    _, resp = api
    resp[("GET", "/message/scheduled")] = {"items": [
        {"id": "B", "send_at": 1785090000, "subject_hash": "CH",
         "message": _content("позже")},
        {"id": "A", "send_at": 1785080000, "subject_hash": "CH",
         "message": _content("раньше")},
    ]}
    out = tools_messages.lenza_get_scheduled("CH")
    assert [x["scheduled_hash"] for x in out] == ["A", "B"]
    assert out[0]["text"] == "раньше"


def test_scheduled_list_filters_by_chat(api):
    calls, _ = api
    tools_messages.lenza_get_scheduled("CH", limit=500)
    params = calls[0][2]
    assert params["subject_hash"] == "CH"
    assert params["limit"] == tools_messages.MAX_SCHEDULED  # потолок API


def test_scheduled_list_without_chat_has_no_filter(api):
    calls, _ = api
    tools_messages.lenza_get_scheduled()
    assert "subject_hash" not in calls[0][2]


def test_cancel_scheduled_deletes_by_id(api):
    calls, _ = api
    out = tools_messages.lenza_cancel_scheduled("S1")
    assert calls == [("DELETE", "/message/scheduled/S1", None)]
    assert out["cancelled"] is True


def test_get_message_unwraps_item(api):
    _, resp = api
    resp[("GET", "/message/M1")] = {
        "item": {"hash": "M1", "message": _content("текст")}}
    assert tools_messages.lenza_get_message("M1")["text"] == "текст"


def test_drafts_report_chat_and_text(api):
    _, resp = api
    resp[("GET", "/chat/draft")] = [
        {"subject_hash": "CH", "message": _content("недописанное"),
         "created_at_ms": 1785000000000000},
    ]
    out = tools_messages.lenza_get_drafts()
    assert out[0]["chat_hash"] == "CH"
    assert out[0]["text"] == "недописанное"


def test_schedule_online_without_send_at(api):
    calls, resp = api
    resp[("POST", "/message/scheduled")] = {"id": "S2", "message": _content("привет")}
    out = tools_messages.lenza_schedule_message(
        "CH", "привет", send_type="online", spoilers=["F1"]
    )
    assert out["scheduled_hash"] == "S2"
    assert out["send_at"] is None
    body = calls[0][2]
    assert body["send_type"] == "ONLINE"
    assert body["spoilers"] == ["F1"]
    assert "send_at" not in body


def test_schedule_validates_send_type_and_time(api):
    with pytest.raises(client.LenzaError, match="send_type"):
        tools_messages.lenza_schedule_message("CH", "x", send_type="LATER")
    with pytest.raises(client.LenzaError, match="send_at"):
        tools_messages.lenza_schedule_message("CH", "x")


def test_send_and_edit_new_params(api):
    from lenza import tools_read, tools_write

    calls, resp = api
    resp[("POST", "/message")] = {"hash": "M1"}
    tools_write.lenza_send_message(
        "CH", "привет", priority="low", tag_names=["urgent"],
        spoilers=["F1"], preserve_draft=True,
    )
    body = next(c[2] for c in calls if c[0] == "POST" and c[1] == "/message")
    assert body["priority"] == "low"
    assert body["tag_names"] == ["urgent"]
    assert body["spoilers"] == ["F1"]
    assert body["preserve_draft"] is True

    tools_write.lenza_edit_message("M1", "исправлено", tag_names=[], spoilers=["F2"])
    patch_body = next(c[2] for c in calls if c[0] == "PATCH")
    assert patch_body["tag_names"] == []
    assert patch_body["spoilers"] == ["F2"]

    with pytest.raises(client.LenzaError, match="priority"):
        tools_write.lenza_send_message("CH", "x", priority="ultra")

    tools_read.lenza_get_attachments("CH", before=10, order="desc")
    tools_read.lenza_get_chat_links("CH", order="asc")
    tools_read.lenza_search_messages("привет", chat_hash="CH", search_by_thread=False)
    assert ("GET", "/chat/CH/attachments",
            {"limit": 50, "before": 10, "order": "DESC"}) in calls
    assert ("GET", "/chat/CH/links", {"order": "ASC"}) in calls
    assert ("GET", "/search/chat/CH",
            {"s": "привет", "limit": 20, "searchByThread": "false"}) in calls

    with pytest.raises(client.LenzaError, match="минимум 3"):
        tools_read.lenza_search_messages("а")
    tools_read.lenza_search_messages("а", chat_hash="CH")


def test_search_messages_fast_and_by_hashes(api):
    from lenza import tools_read

    calls, resp = api
    resp[("GET", "/search/message-new")] = {
        "items": [{"hash": "M1", "message": _content("нашлось"),
                   "created_at_ms": 1785000000000000}],
        "has_more": True,
    }
    out = tools_read.lenza_search_messages_fast("наш", scope="private", before="M0")
    assert out["has_more"] is True
    assert out["messages"][0]["hash"] == "M1"
    assert ("GET", "/search/message-new",
            {"s": "наш", "limit": 20, "offset": 0,
             "scope": "private", "before": "M0"}) in calls

    with pytest.raises(client.LenzaError, match="минимум 3"):
        tools_read.lenza_search_messages_fast("ab")
    with pytest.raises(client.LenzaError, match="scope"):
        tools_read.lenza_search_messages_fast("abc", scope="public")

    resp[("GET", "/messages")] = [
        {"hash": "M1", "message": _content("один"),
         "created_at_ms": 1785000000000000}
    ]
    msgs = tools_read.lenza_get_messages_by_hashes(["M1", "M2"])
    assert msgs[0]["text"] == "один"
    assert ("GET", "/messages", {"ids": "M1,M2"}) in calls
    with pytest.raises(client.LenzaError, match="Не указаны"):
        tools_read.lenza_get_messages_by_hashes([])
