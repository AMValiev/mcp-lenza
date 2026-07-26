"""Нормализация ответов API. Фикстуры сняты с живых payload'ов Lenza."""

from lenza import parsing


def test_item_wrapper():
    """Дефект: attachments/pinned отдаются как {"item": [...]}, код ждал список."""
    assert parsing.as_list({"item": [{"a": 1}], "count": 1}) == [{"a": 1}]


def test_items_wrapper():
    """Дефект: activity отдаётся как {"items": [...]}."""
    assert parsing.as_list({"items": [{"a": 1}]}) == [{"a": 1}]


def test_created_wrapper():
    assert parsing.as_list({"created": [{"a": 1}]}) == [{"a": 1}]


def test_plain_list_passthrough():
    assert parsing.as_list([{"a": 1}]) == [{"a": 1}]


def test_none_and_empty():
    assert parsing.as_list(None) == []
    assert parsing.as_list({}) == []
    assert parsing.as_list({"count": 0}) == []


def test_scalar_returns_empty():
    assert parsing.as_list("строка") == []
    assert parsing.as_list(42) == []


def test_as_dicts_filters_non_dicts():
    assert parsing.as_dicts({"item": [{"a": 1}, "мусор", None]}) == [{"a": 1}]


def test_empty_item_list():
    """Живой ответ пустого чата: {"item": [], "count": 0}."""
    assert parsing.as_list({"item": [], "count": 0}) == []


# ---------- Время ----------

def test_ts_microseconds():
    """Lenza отдаёт created_at_ms в МИКРОсекундах."""
    assert parsing.ts_to_iso(1784907590431688).startswith("2026-07-24T")


def test_ts_seconds():
    assert parsing.ts_to_iso(1784907590).startswith("2026-07-24T")


def test_ts_none_and_zero():
    assert parsing.ts_to_iso(None) is None
    assert parsing.ts_to_iso(0) is None


def test_raw_ts_prefers_ms_field():
    assert parsing.raw_ts({"created_at_ms": 123, "created_at": 456}) == 123


def test_raw_ts_missing():
    assert parsing.raw_ts({}) == 0


# ---------- Текст сообщения ----------

def test_message_text_from_json():
    msg = {"message": '{"text": "привет", "entities": []}'}
    assert parsing.message_text(msg) == "привет"


def test_message_text_plain_fallback():
    assert parsing.message_text({"message": "не json"}) == "не json"


def test_message_text_empty():
    assert parsing.message_text({"message": ""}) == ""
    assert parsing.message_text({}) == ""


# ---------- Файлы и сообщения ----------

def test_slim_file_field_aliases():
    f = parsing.slim_file({"name": "a.rtf", "mime_type": "text/rtf",
                           "size": 10, "id": "f1"})
    assert f["name"] == "a.rtf"
    assert f["mime"] == "text/rtf"
    assert f["hash"] == "f1"


def test_slim_message_enriched():
    """Реакции, тред и вложения должны попадать в выдачу."""
    m = {
        "hash": "m1",
        "created_at_ms": 1784907590431688,
        "user": {"nickname": "Айрат", "hash": "u1"},
        "message": '{"text": "текст"}',
        "attachments": [{"name": "a.png", "mime_type": "image/png"}],
        "reactions": {"1f44d": {"count": 2, "my": False}},
        "thread": {"hash": "t1", "count_replies": 3},
        "is_changed": True,
    }
    out = parsing.slim_message(m)
    assert out["text"] == "текст"
    assert out["author"] == "Айрат"
    assert out["attachments"][0]["name"] == "a.png"
    assert out["reactions"] == {"1f44d": 2}
    assert out["thread"]["replies"] == 3
    assert out["edited"] is True


def test_slim_message_minimal():
    out = parsing.slim_message({"hash": "m1"})
    assert out["hash"] == "m1"
    assert "reactions" not in out
    assert "attachments" not in out


def test_slim_message_user_as_list():
    out = parsing.slim_message({"user": [{"nickname": "Аня"}]})
    assert out["author"] == "Аня"


def test_newest_first_orders_and_limits():
    items = [{"created_at_ms": 1}, {"created_at_ms": 3}, {"created_at_ms": 2}]
    assert [m["created_at_ms"] for m in parsing.newest_first(items)] == [3, 2, 1]
    assert len(parsing.newest_first(items, 2)) == 2
