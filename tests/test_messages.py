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

    for verb in ("get", "post", "delete", "put"):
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
