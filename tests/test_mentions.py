"""Тесты упоминаний. Ключевой дефект — одинаковые метки и общий offset."""

from lenza import parsing


def spans(text, entities):
    return [text[e["offset"]:e["offset"] + e["length"]] for e in entities]


def test_duplicate_labels_get_distinct_offsets():
    """Дефект: text.find() всегда давал первое вхождение, второй не тегался."""
    text, ents = parsing.mention_entities(
        "CH", "@Имя и @Имя",
        [{"user_hash": "u1", "text": "@Имя"},
         {"user_hash": "u2", "text": "@Имя"}])
    assert [e["offset"] for e in ents] == [0, 7]
    assert [e["id"] for e in ents] == ["u1", "u2"]
    assert spans(text, ents) == ["@Имя", "@Имя"]


def test_label_found_in_text():
    text, ents = parsing.mention_entities(
        "CH", "Привет @Арсен, глянь",
        [{"user_hash": "u1", "text": "@Арсен"}])
    assert text == "Привет @Арсен, глянь"
    assert spans(text, ents) == ["@Арсен"]


def test_missing_label_appended():
    text, ents = parsing.mention_entities(
        "CH", "Посмотри пожалуйста", [{"user_hash": "u1", "text": "@Имя"}])
    assert text == "Посмотри пожалуйста @Имя"
    assert spans(text, ents) == ["@Имя"]


def test_missing_label_no_double_space():
    text, _ = parsing.mention_entities(
        "CH", "Текст ", [{"user_hash": "u1", "text": "@Имя"}])
    assert text == "Текст @Имя"


def test_mention_all_chat_type():
    _, ents = parsing.mention_entities(
        "CH", "", [{"user_hash": "all", "text": "@все"}])
    assert ents[0]["mentionType"] == "allChat"
    assert ents[0]["chatHash"] == "CH"


def test_mention_contact_type():
    _, ents = parsing.mention_entities(
        "CH", "@Имя", [{"user_hash": "u1", "text": "@Имя"}])
    assert ents[0]["mentionType"] == "contact"


def test_no_mentions_returns_text_unchanged():
    text, ents = parsing.mention_entities("CH", "текст", None)
    assert (text, ents) == ("текст", [])


def test_mention_without_hash_skipped():
    text, ents = parsing.mention_entities("CH", "текст", [{"text": "@Имя"}])
    assert ents == []
    assert text == "текст"


def test_different_labels_independent_cursors():
    text, ents = parsing.mention_entities(
        "CH", "@Аня и @Боря и @Аня",
        [{"user_hash": "a1", "text": "@Аня"},
         {"user_hash": "b1", "text": "@Боря"},
         {"user_hash": "a2", "text": "@Аня"}])
    assert [e["id"] for e in ents] == ["a1", "b1", "a2"]
    assert [e["offset"] for e in ents] == [0, 7, 15]


def test_mentions_survive_markup_parsing():
    """Метка после разбора разметки должна попасть на правильный offset."""
    clean, ents = parsing.parse_markup("<b>жир</b> привет @Имя")
    clean, mentions = parsing.mention_entities(
        "CH", clean, [{"user_hash": "u1", "text": "@Имя"}])
    assert clean == "жир привет @Имя"
    assert spans(clean, mentions) == ["@Имя"]
