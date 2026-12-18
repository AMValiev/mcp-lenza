"""Опросы (Polls): создание, получение, голосование, закрытие, список голосовавших."""

import json

import pytest

from lenza import client, tools_polls


@pytest.fixture
def api(monkeypatch):
    calls = []
    responses = {}

    def make(method):
        def fn(path, body=None, params=None):
            calls.append((method, path, body or params))
            return responses.get((method, path), {})
        return fn

    for verb in ("get", "post", "delete", "put", "patch"):
        monkeypatch.setattr(client, verb, make(verb.upper()))

    def request(method, path, *, params=None, json_body=None, data=None, files=None):
        calls.append((method, path, params, json_body))
        return responses.get((method, path), {})

    monkeypatch.setattr(client, "request", request)
    return calls, responses


def test_create_poll_sends_json_payload(api):
    calls, resp = api
    resp[("POST", "/message")] = {"hash": "M1"}
    out = tools_polls.lenza_create_poll(
        "CH", "Какой день?", ["Пн", "Вт"],
        description="Встреча", poll_type="quiz", is_anonymous=False,
    )
    assert out == {"hash": "M1"}
    body = calls[0][2]
    assert body["subject_hash"] == "CH"
    poll = json.loads(body["poll"])
    assert poll["question"] == "Какой день?"
    assert poll["options"] == ["Пн", "Вт"]
    assert poll["type"] == "quiz"
    assert poll["is_anonymous"] is False
    assert poll["description"] == "Встреча"


def test_create_poll_validates_inputs(api):
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_polls.lenza_create_poll("CH", "  ", ["A", "B"])
    with pytest.raises(client.LenzaError, match="255"):
        tools_polls.lenza_create_poll("CH", "x" * 256, ["A", "B"])
    with pytest.raises(client.LenzaError, match="от 2 до 12"):
        tools_polls.lenza_create_poll("CH", "Q", ["Only one"])
    with pytest.raises(client.LenzaError, match="poll_type"):
        tools_polls.lenza_create_poll("CH", "Q", ["A", "B"], poll_type="ranked")


def test_get_vote_close_and_voters(api):
    calls, resp = api
    resp[("GET", "/message/M1/poll")] = {"question": "Q", "options": []}
    resp[("POST", "/message/M1/poll/vote")] = {"voted": True}
    resp[("POST", "/message/M1/poll/close")] = {"closed": True}
    resp[("GET", "/message/M1/poll/options/O1/voters")] = [{"hash": "U1"}]

    assert tools_polls.lenza_get_poll("M1", compact_voters=True)["question"] == "Q"
    assert tools_polls.lenza_vote_poll("M1", ["O1"], compact_voters=True) == {
        "voted": True
    }
    assert tools_polls.lenza_close_poll("M1") == {"closed": True}
    assert tools_polls.lenza_get_poll_voters("M1", "O1", limit=200) == [{"hash": "U1"}]

    assert ("GET", "/message/M1/poll", {"compact_voters": "true"}) in calls
    assert ("POST", "/message/M1/poll/vote",
            {"compact_voters": "true"}, {"option_ids": ["O1"]}) in calls
    assert ("POST", "/message/M1/poll/close", None, None) in calls
    assert ("GET", "/message/M1/poll/options/O1/voters",
            {"limit": 50, "offset": 0}) in calls
