"""Треды: папка «Треды», непрочитанные, карточка, подписка."""

import pytest

from lenza import client, tools_threads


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
    return calls, responses


def test_get_threads_builds_filters_and_clamps(api):
    calls, resp = api
    resp[("GET", "/threads")] = [{"hash": "T1"}]
    out = tools_threads.lenza_get_threads(
        subject_hash="C1", filter_by="UNREAD",
        with_archived=True, limit=500, offset=10,
    )
    assert out == [{"hash": "T1"}]
    assert calls == [(
        "GET", "/threads",
        {"limit": 100, "offset": 10, "subject_hash": "C1",
         "filter": "unread", "with_archived": "true"},
    )]


def test_get_threads_rejects_bad_filter(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_threads.lenza_get_threads(filter_by="archived")


def test_get_unread_threads_and_chat_threads(api):
    calls, resp = api
    resp[("GET", "/threads/unread")] = {"count": 2, "items": []}
    resp[("GET", "/chat/C1/threads")] = [{"hash": "T2"}]

    unread = tools_threads.lenza_get_unread_threads(subject_hash="C1", thread_hash="T1")
    chat_t = tools_threads.lenza_get_chat_threads("C1", search="релиз", limit=200)
    assert unread["count"] == 2
    assert chat_t == [{"hash": "T2"}]
    assert ("GET", "/threads/unread",
            {"subject_hash": "C1", "thread_hash": "T1"}) in calls
    assert ("GET", "/chat/C1/threads",
            {"limit": 100, "offset": 0, "s": "релиз"}) in calls


def test_get_thread_and_subscribe(api):
    calls, resp = api
    resp[("GET", "/thread/T1")] = {"hash": "T1", "title": "Ветка"}
    assert tools_threads.lenza_get_thread("T1")["hash"] == "T1"

    assert tools_threads.lenza_subscribe_thread("T1", True) == {
        "thread_hash": "T1", "subscribed": True
    }
    assert tools_threads.lenza_subscribe_thread("T1", False) == {
        "thread_hash": "T1", "subscribed": False
    }
    assert ("PUT", "/chat/T1/subscribe", None) in calls
    assert ("DELETE", "/chat/T1/unsubscribe", None) in calls
