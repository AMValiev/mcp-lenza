"""Управление чатами: создание, участники, свойства, архив.

Здесь же закреплено, что операции, меняющие состав моих чатов, сбрасывают
кэш списка — иначе созданный чат «не появляется», а покинутый «остаётся».
"""

import pytest

from lenza import app, client, tools_chats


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


@pytest.fixture
def cache_flushed(monkeypatch):
    """Считает сбросы кэша списка чатов."""
    hits = []
    monkeypatch.setattr(tools_chats, "invalidate_chats",
                        lambda: hits.append(True))
    return hits


def test_create_chat_sends_type_and_title(api, cache_flushed):
    calls, resp = api
    resp[("POST", "/chat")] = {"hash": "C1", "title": "Тест", "type": "group"}
    out = tools_chats.lenza_create_chat("Тест", "group", "описание")
    assert out["chat_hash"] == "C1"
    body = calls[0][2]
    assert body == {
        "title": "Тест",
        "type": "group",
        "description": "описание",
        "to_users": [],
        "is_voice": False,
        "is_company": False,
    }


def test_create_chat_prefers_channel_section_over_starred(api, cache_flushed):
    calls, resp = api
    resp[("POST", "/chat")] = {"hash": "C1", "title": "Канал", "type": "group"}
    resp[("GET", "/section")] = [
        {"id": "S_STAR", "type": "STARRED"},
        {"id": "S_CHAN", "type": "CHANNEL"},
    ]
    tools_chats.lenza_create_chat(
        "Канал", "channel", section_id=None, avatar_hash="AV1"
    )
    assert calls[0][2]["avatar_hash"] == "AV1"
    assert ("PUT", "/section/S_CHAN/C1", None) in calls


def test_create_chat_uses_explicit_section_id(api, cache_flushed):
    calls, resp = api
    resp[("POST", "/chat")] = {"hash": "C1", "title": "Гр", "type": "group"}
    tools_chats.lenza_create_chat("Гр", section_id="S_CUSTOM")
    assert calls[0][2]["section_id"] == "S_CUSTOM"
    assert ("PUT", "/section/S_CUSTOM/C1", None) in calls
    assert not any(c[1] == "/section" for c in calls)


def test_create_chat_adds_users_in_one_call(api, cache_flushed):
    calls, resp = api
    resp[("POST", "/chat")] = {"hash": "C1"}
    out = tools_chats.lenza_create_chat("Тест", user_hashes=["U1", "U2"])
    assert out["added_users"] == ["U1", "U2"]
    # массив уходит через запятую, а не повтором параметра
    assert ("POST", "/chat/C1/user", {"users": "U1,U2"}) in calls


def test_create_chat_rejects_unknown_type(api):
    with pytest.raises(client.LenzaError, match="неизвестен"):
        tools_chats.lenza_create_chat("Тест", "супергруппа")


def test_create_chat_rejects_empty_title(api):
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_chats.lenza_create_chat("   ")


def test_create_chat_flushes_chat_list_cache(api, cache_flushed):
    _, resp = api
    resp[("POST", "/chat")] = {"hash": "C1"}
    tools_chats.lenza_create_chat("Тест")
    assert cache_flushed == [True]


def test_leave_chat_flushes_cache(api, cache_flushed):
    calls, _ = api
    tools_chats.lenza_leave_chat("C1")
    assert calls == [("DELETE", "/chat/C1/out", None)]
    assert cache_flushed == [True]


def test_archive_and_restore_use_opposite_verbs(api, cache_flushed):
    calls, _ = api
    tools_chats.lenza_archive_chat("C1")
    tools_chats.lenza_archive_chat("C1", restore=True)
    assert [c[0] for c in calls] == ["POST", "DELETE"]
    assert all(c[1] == "/chat/C1/archive" for c in calls)


def test_add_users_rejects_empty_list(api):
    with pytest.raises(client.LenzaError, match="Не указаны участники"):
        tools_chats.lenza_add_users("C1", [])


def test_remove_user_deletes_by_users_param(api):
    calls, _ = api
    tools_chats.lenza_remove_user("C1", "U1")
    assert calls == [("DELETE", "/chat/C1/user", {"users": "U1"})]


def test_delete_chat_flushes_cache(api, cache_flushed):
    calls, _ = api
    out = tools_chats.lenza_delete_chat("C1")
    assert calls == [("DELETE", "/chat/C1/delete", None)]
    assert out == {"chat_hash": "C1", "deleted": True}
    assert cache_flushed == [True]


def test_set_title_rejects_empty(api):
    with pytest.raises(client.LenzaError, match="пустым"):
        tools_chats.lenza_set_chat_title("C1", "  ")


def test_set_title_and_description(api):
    calls, _ = api
    tools_chats.lenza_set_chat_title("C1", "Новое")
    tools_chats.lenza_set_chat_description("C1", "Описание")
    assert calls == [
        ("PATCH", "/chat/C1", {"title": "Новое"}),
        ("PATCH", "/chat/C1", {"description": "Описание"}),
    ]


def test_description_can_be_cleared(api):
    calls, _ = api
    tools_chats.lenza_set_chat_description("C1", "")
    assert calls == [("PATCH", "/chat/C1", {"description": ""})]


def test_settings_read_nested_block(api):
    _, resp = api
    resp[("GET", "/chat/info")] = {
        "title": "Тест", "type": "group", "role": "OWNER",
        "created_at": 1785000000,
        "settings": {"view_history": True, "write_message_who": "ADMIN",
                     "user_add_user": False, "add_reaction": True},
    }
    out = tools_chats.lenza_get_chat_settings("C1")
    assert out["my_role"] == "OWNER"
    assert out["who_can_write"] == "ADMIN"
    assert out["can_add_users"] is False
    assert out["created"] == "2026-07-25T17:20:00+00:00"


def test_settings_survive_missing_block(api):
    _, resp = api
    resp[("GET", "/chat/info")] = {"title": "Тест"}
    out = tools_chats.lenza_get_chat_settings("C1")
    assert out["who_can_write"] is None


def test_thread_count_takes_no_chat(api):
    """Ручка глобальная: разбивки по чатам API не даёт."""
    calls, resp = api
    resp[("GET", "/chat/thread/count")] = {"count": 63}
    out = tools_chats.lenza_get_thread_count()
    assert out == {"threads_total": 63}
    assert calls[0][2] is None


def test_export_passes_dates(api):
    calls, _ = api
    tools_chats.lenza_get_chat_export("C1", "2026-07-01", "2026-07-26")
    assert calls[0][2] == {"from_date": "2026-07-01", "to_date": "2026-07-26"}


def test_export_wraps_list_answer(api):
    _, resp = api
    resp[("GET", "/chat/C1/export")] = []
    assert tools_chats.lenza_get_chat_export("C1") == {"result": []}


def test_invalidate_chats_clears_real_cache(monkeypatch):
    """Проверка самого сброса, без заглушки."""
    monkeypatch.setattr(client, "get", lambda p, params=None: [{"hash": "C1"}])
    app.all_chats(force=True)
    app.invalidate_chats()
    monkeypatch.setattr(client, "get", lambda p, params=None: [{"hash": "C2"}])
    assert [c["hash"] for c in app.all_chats()] == ["C2"]
