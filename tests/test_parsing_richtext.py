"""Регресс-тесты парсера rich text. Каждый закрывает найденный дефект."""

import json

from lenza import parsing


def styled(text):
    """Разбор -> {тип entity: подсвеченная подстрока}."""
    clean, entities = parsing.parse_markup(text)
    return clean, {e["type"]: clean[e["offset"]:e["offset"] + e["length"]]
                   for e in entities}


def test_link_offset_after_html_tag():
    """Дефект: offset ссылки считался до вырезания HTML, стиль уезжал."""
    clean, spans = styled("<b>жир</b> и [ссылка](https://ex.com) после")
    assert clean == "жир и ссылка после"
    assert spans[parsing.BOLD] == "жир"
    assert spans[parsing.LINK] == "ссылка"


def test_link_url_preserved():
    _, entities = parsing.parse_markup("[отчёт](https://ex.com/a?b=1)")
    link = [e for e in entities if e["type"] == parsing.LINK][0]
    assert link["url"] == "https://ex.com/a?b=1"


def test_markdown_bold_italic_strike_code():
    """Дефект: Markdown был обещан в описании, но не реализован."""
    clean, spans = styled("**жир** и *кур* и ~~зач~~ и `код`")
    assert clean == "жир и кур и зач и код"
    assert spans[parsing.BOLD] == "жир"
    assert spans[parsing.ITALIC] == "кур"
    assert spans[parsing.STRIKE] == "зач"
    assert spans[parsing.CODE] == "код"


def test_markdown_underscore_bold():
    clean, spans = styled("__жирный__")
    assert clean == "жирный"
    assert spans[parsing.BOLD] == "жирный"


def test_generics_are_not_eaten():
    """Дефект: regex HTML съедал <String> в List<String>."""
    src = "Тип List<String> и Vec<u8> в коде"
    clean, entities = parsing.parse_markup(src)
    assert clean == src
    assert entities == []


def test_unknown_tag_kept_as_text():
    clean, _ = parsing.parse_markup("<Тип> и <custom-tag>")
    assert clean == "<Тип> и <custom-tag>"


def test_offsets_after_angle_brackets():
    """Смещения считаются по чистому тексту — так их читает клиент Lenza."""
    clean, spans = styled("List<String> и **жир**")
    assert clean == "List<String> и жир"
    assert spans[parsing.BOLD] == "жир"


def test_code_snippet_keeps_brackets():
    clean, spans = styled("`Vec<u8>`")
    assert spans[parsing.CODE] == "Vec<u8>"


def test_roundtrip_escape_helpers():
    src = "a<b>c"
    assert parsing.unescape_angle(parsing.escape_angle(src)) == src


def test_header_and_quote():
    clean, spans = styled("# Заголовок\nтекст\n> цитата")
    assert clean == "Заголовок\nтекст\nцитата"
    assert spans[parsing.HEADER] == "Заголовок"
    assert spans[parsing.QUOTE] == "цитата"


def test_code_block_lang_and_lines():
    clean, entities = parsing.parse_markup("```python\nprint(1)\nprint(2)\n```")
    block = [e for e in entities if e["type"] == parsing.CODE_BLOCK][0]
    assert clean == "print(1)\nprint(2)"
    assert block["lang"] == "python"
    assert block["lines"] == ["print(1)\n", "print(2)\n"]


def test_html_all_supported_tags():
    clean, spans = styled("<b>b</b><i>i</i><u>u</u><s>s</s><code>c</code>")
    assert clean == "biusc"
    assert spans[parsing.BOLD] == "b"
    assert spans[parsing.ITALIC] == "i"
    assert spans[parsing.UNDERLINE] == "u"
    assert spans[parsing.STRIKE] == "s"
    assert spans[parsing.CODE] == "c"


def test_nested_html_tags():
    clean, entities = parsing.parse_markup("<b>жирный <i>и курсив</i></b>")
    assert clean == "жирный и курсив"
    types = {e["type"] for e in entities}
    assert types == {parsing.BOLD, parsing.ITALIC}


def test_unclosed_tag_does_not_break():
    clean, entities = parsing.parse_markup("<b>незакрытый текст")
    assert clean == "незакрытый текст"
    assert entities == []


def test_stray_closing_tag_ignored():
    clean, entities = parsing.parse_markup("текст</b> дальше")
    assert clean == "текст дальше"
    assert entities == []


def test_empty_and_plain_text():
    assert parsing.parse_markup("") == ("", [])
    assert parsing.parse_markup("просто текст") == ("просто текст", [])


def test_entities_sorted_by_offset():
    _, entities = parsing.parse_markup("*a* обычный **b** и `c`")
    offsets = [e["offset"] for e in entities]
    assert offsets == sorted(offsets)


def test_single_paragraph_entity():
    """Дефект: параграф добавляли и парсер, и сборщик content — было два."""
    body = json.loads(parsing.content_json("привет", []))
    paragraphs = [e for e in body["entities"] if e["type"] == parsing.PARAGRAPH]
    assert len(paragraphs) == 1
    assert paragraphs[0]["length"] == len("привет")


def test_build_content_has_one_paragraph():
    _, body = parsing.build_content("CH", "<b>жир</b> привет",
                                    [{"user_hash": "u1", "text": "@Имя"}])
    entities = json.loads(body)["entities"]
    assert sum(1 for e in entities if e["type"] == parsing.PARAGRAPH) == 1


def test_content_version_and_text():
    _, body = parsing.build_content("CH", "**жир**")
    parsed = json.loads(body)
    assert parsed["version"] == 2
    assert parsed["text"] == "жир"


def test_content_escapes_text_but_not_offsets():
    """Санитайзер режет < из JSON, но клиент считает offset по чистому тексту.

    Поэтому в JSON уходит экранированный текст, а length у entity —
    по неэкранированной длине. Иначе подсветка красила лишние символы.
    """
    _, body = parsing.build_content("CH", "`Vec<u8>` дальше")
    parsed = json.loads(body)
    assert parsed["text"] == "`Vec&lt;u8&gt;` дальше".replace("`", "")
    code = [e for e in parsed["entities"] if e["type"] == parsing.CODE][0]
    assert code["length"] == len("Vec<u8>")
    paragraph = [e for e in parsed["entities"]
                 if e["type"] == parsing.PARAGRAPH][0]
    assert paragraph["length"] == len("Vec<u8> дальше")


def test_content_escapes_bare_angle():
    """«5<7» обрезало сообщение: JSON рвался на символе <."""
    _, body = parsing.build_content("CH", "если 5<7 то")
    parsed = json.loads(body)
    assert "<" not in parsed["text"]
    assert parsing.unescape_angle(parsed["text"]) == "если 5<7 то"


def test_content_escapes_code_block_lines():
    _, body = parsing.build_content("CH", "```java\nList<String> x;\n```")
    block = [e for e in json.loads(body)["entities"]
             if e["type"] == parsing.CODE_BLOCK][0]
    assert block["lines"] == ["List&lt;String&gt; x;\n"]
    assert block["length"] == len("List<String> x;")


def test_offsets_in_utf16_units():
    """Дефект: эмодзи вне BMP сдвигал разметку — клиент мерит в UTF-16 units.

    В «📌 » 1 code point, но 2 UTF-16 units, поэтому жирный начинался на
    символ раньше, а на границе surrogate pair эмодзи рвался на «◆◆».
    """
    _, body = parsing.build_content("CH", "📌 **жир** 💼 [ссылка](https://ex.com)")
    parsed = json.loads(body)
    text = parsed["text"]
    ents = {e["type"]: e for e in parsed["entities"]}

    def u16_slice(e):
        raw = text.encode("utf-16-le")
        o, length = e["offset"], e["length"]
        return raw[o * 2:(o + length) * 2].decode("utf-16-le")

    assert u16_slice(ents[parsing.BOLD]) == "жир"
    assert u16_slice(ents[parsing.LINK]) == "ссылка"
    assert u16_slice(ents[parsing.PARAGRAPH]) == text


def test_bare_url_autolinked():
    """Дефект: сервер не автолинкует, голый URL оставался обычным текстом."""
    _, ents = parsing.parse_markup("Сделка: https://b24.ru/crm/deal/238/")
    link = [e for e in ents if e["type"] == parsing.AUTOLINK][0]
    assert link["url"] == "https://b24.ru/crm/deal/238/"


def test_autolink_strips_trailing_punctuation():
    _, ents = parsing.parse_markup("см. https://ex.com/a, дальше")
    assert [e["url"] for e in ents if e.get("url")] == ["https://ex.com/a"]


def test_autolink_skips_anchor_range():
    """Якорь уже накрыт entity — второй ссылки на тот же участок быть не должно."""
    _, ents = parsing.parse_markup("[сделка](https://ex.com/238/)")
    assert len([e for e in ents if e.get("url")]) == 1


def test_autolink_no_duplicate_inside_markup():
    """Дефект автолинка: nested() вызывал parse_markup, URL в якоре линковался дважды."""
    for src in ("[https://ex.com](https://ex.com)", "**жир https://ex.com**",
                "[см https://a.com](https://b.com)"):
        _, ents = parsing.parse_markup(src)
        assert len([e for e in ents if e.get("url")]) == 1, src


def test_autolink_skips_code():
    """URL в `коде` линковать нельзя — код должен остаться кодом."""
    _, ents = parsing.parse_markup("`curl https://ex.com`")
    assert not [e for e in ents if e.get("url")]


def test_mentions_accept_json_string():
    """Дефект: MCP-клиент передавал массив строкой, упоминание молча терялось."""
    _, body = parsing.build_content(
        "CH", "итог\n\n@Арсен",
        '[{"user_hash": "u1", "text": "@Арсен"}]')
    ments = [e for e in json.loads(body)["entities"] if e["type"] == "MENTION"]
    assert len(ments) == 1 and ments[0]["id"] == "u1"


def test_anchor_link_is_clickable_type():
    """Дефект: якорь уходил как TextUrl и отображался обычным текстом."""
    _, ents = parsing.parse_markup("[сделка](https://ex.com/238/)")
    assert ents[0]["type"] == parsing.LINK == "MessageEntityUrl"


def test_bare_url_stays_autolink():
    """Якорь = сам URL: остаётся TextUrl, иначе клиент не рисует превью."""
    _, ents = parsing.parse_markup("[https://ex.com](https://ex.com)")
    assert ents[0]["type"] == parsing.AUTOLINK


def test_mention_offset_after_emoji():
    """Упоминание после эмодзи тегалось не целиком: «@Ар» синий, «сен» текст."""
    _, body = parsing.build_content("CH", "📌 итог\n\n@Арсен",
                                    [{"user_hash": "u1", "text": "@Арсен"}])
    parsed = json.loads(body)
    raw = parsed["text"].encode("utf-16-le")
    m = [e for e in parsed["entities"] if e["type"] == "MENTION"][0]
    o, length = m["offset"], m["length"]
    assert raw[o * 2:(o + length) * 2].decode("utf-16-le") == "@Арсен"
