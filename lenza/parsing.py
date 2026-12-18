"""Разбор и нормализация данных Lenza.

Три задачи:
  * нормализация ответов API — они приходят в несовместимых обёртках
    (`item`, `items`, `created`, плоский список);
  * облегчённые представления сообщений/файлов для LLM;
  * rich text: разметка -> entities Lenza и упоминания.
"""

import json
import re
from datetime import datetime, timezone

UUID_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
    re.IGNORECASE)

# Ключи-обёртки, в которых Lenza отдаёт коллекции. Порядок важен: `item`
# встречается у файлов/закрепов/пагинации, `items` — у активности,
# `created` — у списков чатов и пользователей.
_LIST_KEYS = ("item", "items", "created", "list", "data")


def as_list(data):
    """Любой ответ-коллекцию приводит к списку.

    Закрывает дефекты, из-за которых attachments/pinned/activity/links
    всегда возвращали пустоту: код ждал список или ключ `items`, а API
    отдавал `{"item": [...]}`.
    """
    if data is None:
        return []
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in _LIST_KEYS:
            val = data.get(key)
            if isinstance(val, list):
                return val
        return []
    return []


def as_dicts(data):
    """Список только словарей — защита от строк/None внутри коллекции."""
    return [x for x in as_list(data) if isinstance(x, dict)]


def raw_ts(message):
    """Сырое время сообщения. API отдаёт микросекунды в *_ms."""
    for key in ("created_at_ms", "created_at", "updated_at_ms", "date"):
        val = message.get(key)
        if isinstance(val, (int, float)) and val:
            return val
    return 0


def ts_to_iso(raw):
    """Время Lenza -> ISO-8601 UTC. Автоопределение сек/мс/мкс."""
    if not raw:
        return None
    val = float(raw)
    # порог ~ 1e11 — секунды до 5138 года; всё выше это мс или мкс
    while val > 1e11:
        val /= 1000.0
    try:
        return datetime.fromtimestamp(val, timezone.utc).isoformat()
    except (OSError, OverflowError, ValueError):
        return None


def message_text(message):
    """Текст сообщения. Lenza хранит его как JSON-строку в поле `message`."""
    if not isinstance(message, dict):
        return ""
    raw = message.get("message") or message.get("content") or message.get("text") or ""
    if not isinstance(raw, str):
        return str(raw)
    try:
        parsed = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        # сообщения, отправленные до экранирования, могли остаться битым JSON
        return unescape_angle(raw)
    if isinstance(parsed, dict):
        return unescape_angle(parsed.get("text", raw))
    return unescape_angle(raw)


def slim_file(f):
    """Файл: только полезное. `filename` у разных эндпоинтов зовётся по-разному."""
    if not isinstance(f, dict):
        return None
    return {
        "name": f.get("name") or f.get("filename"),
        "mime": f.get("mime_type") or f.get("mime"),
        "type": f.get("type"),
        "size": f.get("size"),
        "url": f.get("url"),
        "hash": f.get("id") or f.get("hash"),
        "message_hash": f.get("message_hash"),
    }


def _slim_user(user):
    if isinstance(user, list):
        user = user[0] if user else {}
    if not isinstance(user, dict):
        return None, None
    return user.get("nickname") or user.get("login"), user.get("hash")


def slim_message(m):
    """Сообщение для LLM: текст, автор, время, вложения, реакции, тред."""
    if not isinstance(m, dict):
        return {}
    author, author_hash = _slim_user(m.get("user"))
    out = {
        "hash": m.get("hash"),
        "date": ts_to_iso(raw_ts(m)),
        "author": author,
        "author_hash": author_hash,
        "text": message_text(m),
    }

    files = [slim_file(f) for f in as_dicts(m.get("attachments"))]
    files = [f for f in files if f]
    if files:
        out["attachments"] = files

    # реакции: {"1f44d": {"count": 1, "my": false}}
    reactions = m.get("reactions")
    if isinstance(reactions, dict) and reactions:
        out["reactions"] = {
            name: (info.get("count") if isinstance(info, dict) else info)
            for name, info in reactions.items()
        }

    thread = m.get("thread")
    if isinstance(thread, dict) and thread.get("hash"):
        out["thread"] = {
            "hash": thread.get("hash"),
            "replies": thread.get("count_replies"),
            "last_reply": ts_to_iso(thread.get("last_reply_at")),
        }

    if m.get("is_delete") or m.get("is_cancel"):
        out["deleted"] = True
    if m.get("is_changed"):
        out["edited"] = True
    if m.get("pin"):
        out["pinned"] = True
    if m.get("forward"):
        out["forwarded"] = True
    return out


def slim_messages(items, limit=None):
    out = [slim_message(m) for m in as_dicts(items)]
    return out[:limit] if limit else out


def newest_first_slim(items, limit=None):
    """Сортировка уже облегчённых сообщений: время там ISO-строкой."""
    ordered = sorted(items, key=lambda m: m.get("date") or "", reverse=True)
    return ordered[:limit] if limit else ordered


def newest_first(items, limit=None):
    """Сортировка по времени убыванием; limit применяется после сортировки."""
    ordered = sorted(as_dicts(items), key=raw_ts, reverse=True)
    return ordered[:limit] if limit else ordered


# ---------- Rich text ----------

# Типы entity сняты с эталона GUI-клиента Lenza: зачёркнутый — Strike
# (не Strikethrough), ссылка — TextUrl (не Link).
BOLD = "MessageEntityBold"
ITALIC = "MessageEntityItalic"
UNDERLINE = "MessageEntityUnderline"
STRIKE = "MessageEntityStrike"
CODE = "MessageEntityCode"
CODE_BLOCK = "MessageEntityCodeBlock"
QUOTE = "MessageEntityBlockquote"
HEADER = "MessageEntityHeader"
# Гиперссылка с текстом-якорем. TextUrl штатный клиент ставит только когда
# видимый текст сам является URL (автолинк) — на якоре он не кликабелен,
# ссылка отображалась обычным текстом.
LINK = "MessageEntityUrl"
AUTOLINK = "MessageEntityTextUrl"
PARAGRAPH = "MessageParagraph"
UNORDERED_LIST = "MessageUnorderedList"
ORDERED_LIST = "MessageOrderedList"

# Только эти HTML-теги считаются разметкой. Всё остальное (<String>, <T>,
# <Тип>) остаётся в тексте как есть — иначе дженерики молча терялись.
HTML_TAGS = {
    "b": BOLD, "strong": BOLD,
    "i": ITALIC, "em": ITALIC,
    "u": UNDERLINE,
    "s": STRIKE, "strike": STRIKE, "del": STRIKE,
    "code": CODE, "pre": CODE_BLOCK,
    "blockquote": QUOTE,
    "h1": HEADER, "h2": HEADER, "h3": HEADER,
}

_TOKEN = re.compile(
    r"```(?P<lang>[a-zA-Z0-9_+.-]*)[ \t]*\n?(?P<fence>.*?)```"
    r"|`(?P<code>[^`\n]+)`"
    r"|\[(?P<ltext>[^\]\n]+)\]\((?P<lurl>[^)\s]+)\)"
    r"|<(?P<close>/?)(?P<tag>[a-zA-Z][a-zA-Z0-9]*)(?P<attrs>[^>]*)>"
    r"|\*\*(?P<bold>(?:[^*]|\*(?!\*))+?)\*\*"
    r"|__(?P<bold2>[^_\n]+?)__"
    r"|~~(?P<strike>[^~\n]+?)~~"
    r"|(?<![*\w])\*(?P<ital>[^*\n]+?)\*(?!\*)"
    r"|(?P<hnl>^|\n)(?P<hmark>\#{1,3})[ ]+(?P<htext>[^\n]+)"
    r"|(?P<qnl>^|\n)>[ ]?(?P<qtext>[^\n]+)",
    re.DOTALL)


def escape_angle(text):
    """Экранирует < и > как HTML-сущности.

    Обязательно для отправки: серверный санитайзер Lenza удаляет всё, что
    выглядит тегом, из самой JSON-строки content — «5<7» обрезало сообщение.
    Сущности проходят без потерь.
    """
    return text.replace("<", "&lt;").replace(">", "&gt;")


def unescape_angle(text):
    """Обратное преобразование — для чтения текста, пришедшего от API."""
    return text.replace("&lt;", "<").replace("&gt;", ">")


def u16_len(text):
    """Длина строки в UTF-16 code units — единицах, которыми мерит клиент Lenza.

    Символы вне BMP (эмодзи 📌, 💼) занимают там 2 единицы вместо одного
    code point в Python.
    """
    return len(text.encode("utf-16-le")) // 2


def to_u16_offsets(text, entities):
    """Пересчитывает offset/length сущностей из code points в UTF-16 units.

    Штатный клиент Lenza (JS) применяет разметку к строке как к массиву
    UTF-16: каждый эмодзи вне BMP перед сущностью сдвигал её на 1 символ,
    а сдвиг на границу surrogate pair рвал эмодзи на «◆◆». Здесь и только
    здесь смещения переводятся в единицы клиента — парсер продолжает
    считать в привычных code points.
    """
    out = []
    for e in entities:
        o = int(e.get("offset", 0))
        length = int(e.get("length", 0))
        item = dict(e)
        item["offset"] = u16_len(text[:o])
        item["length"] = u16_len(text[o:o + length])
        out.append(item)
    return out


def _code_block_entity(offset, snippet, lang):
    return {
        "type": CODE_BLOCK,
        "offset": offset,
        "length": len(snippet),
        "lang": lang or "undefined",
        "lines": [line + "\n" for line in snippet.splitlines()] or ["\n"],
    }


def _shift(entities, delta):
    for e in entities:
        e["offset"] += delta
    return entities


class _Parser:
    """Разбор разметки одним проходом.

    Offset каждой entity считается по ИТОГОВОМУ тексту: буфер растёт
    синхронно с разбором, поэтому смещения не «уезжают» при вырезании
    тегов — в отличие от прежней двухпроходной схемы.
    """

    # Парные конструкции markdown: группа -> тип entity
    _PAIRED = (("bold", BOLD), ("bold2", BOLD), ("strike", STRIKE),
               ("ital", ITALIC), ("htext", HEADER), ("qtext", QUOTE))

    def __init__(self):
        self.parts = []
        self.length = 0
        self.entities = []
        self.stack = []

    def emit(self, text):
        """Добавляет текст в буфер.

        Экранирование здесь НЕ делается: клиент Lenza расшифровывает
        сущности перед применением offset, поэтому смещения обязаны
        считаться по чистому тексту. Экранирует content_json при отправке.
        """
        if not text:
            return
        self.parts.append(text)
        self.length += len(text)

    def add(self, entity):
        self.entities.append(entity)

    def nested(self, src):
        """Вложенная разметка (внутри ссылки, жирного, заголовка).

        Идёт через _Parser напрямую, БЕЗ автолинка: иначе URL внутри якоря
        получал вторую entity поверх самой ссылки. Автолинк применяется один
        раз к итоговому тексту в parse_markup.
        """
        inner, sub = _Parser().run(src)
        self.entities.extend(_shift(sub, self.length))
        return inner

    def run(self, src):
        pos = 0
        while pos < len(src):
            m = _TOKEN.search(src, pos)
            if not m:
                self.emit(src[pos:])
                break
            self.emit(src[pos:m.start()])
            pos = m.end()
            self.token(m)
        # Незакрытые теги игнорируем: текст выведен, разметка не применяется.
        self.entities.sort(key=lambda e: (e["offset"], -e["length"]))
        return "".join(self.parts), self.entities

    def token(self, m):
        g = m.group
        if g("fence") is not None:
            snippet = g("fence").rstrip("\n")
            self.add(_code_block_entity(self.length, snippet, g("lang")))
            self.emit(snippet)
        elif g("code") is not None:
            self.add({"type": CODE, "offset": self.length,
                      "length": len(g("code"))})
            self.emit(g("code"))
        elif g("ltext") is not None:
            start = self.length
            inner = self.nested(g("ltext"))
            url = g("lurl")
            # Якорь = сам URL -> автолинк (клиент рисует превью ссылки).
            kind = AUTOLINK if inner.strip() == url else LINK
            self.add({"type": kind, "offset": start, "length": len(inner),
                      "url": url, "isBolder": False, "isNoPreview": False})
            self.emit(inner)
        elif g("tag") is not None:
            self.html_tag(m)
        else:
            self.paired(g)

    def html_tag(self, m):
        tag = m.group("tag").lower()
        ent_type = HTML_TAGS.get(tag)
        if ent_type is None:
            # Не разметка: <String>, <T>, <Тип>. Возвращаем в текст как есть.
            self.emit(m.group(0))
            return
        if m.group("close"):
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    _, start = self.stack.pop(i)
                    self.close_tag(ent_type, start)
                    return
            return  # закрывающий без открывающего — молча пропускаем
        self.stack.append((tag, self.length))

    def close_tag(self, ent_type, start):
        length = self.length - start
        if length <= 0:
            return
        if ent_type == CODE_BLOCK:
            snippet = "".join(self.parts)[start:]
            self.add(_code_block_entity(start, snippet, None))
        else:
            self.add({"type": ent_type, "offset": start, "length": length})

    def paired(self, g):
        for group, ent_type in self._PAIRED:
            raw = g(group)
            if raw is None:
                continue
            # Заголовок и цитата якорятся на начало строки — перенос сохраняем
            if group in ("htext", "qtext"):
                self.emit(g("hnl") if group == "htext" else g("qnl"))
            start = self.length
            inner = self.nested(raw)
            self.emit(inner)
            self.add({"type": ent_type, "offset": start, "length": len(inner)})
            return


_BARE_URL = re.compile(r"https?://[^\s<>\"'）)\]]+")


def autolink(text, entities):
    """Вешает MessageEntityTextUrl на голые URL в тексте.

    Сервер Lenza НЕ автолинкует: штатный клиент сам ставит entity, иначе
    ссылка остаётся некликабельным текстом. Участки, уже накрытые другой
    entity со ссылкой, не трогаем — чтобы не дублировать разметку якоря.
    """
    # Участки со ссылкой уже размечены; код линковать нельзя — `curl https://…`
    # должен остаться кодом.
    taken = [(e["offset"], e["offset"] + e["length"]) for e in entities
             if e.get("url") or e["type"] in (CODE, CODE_BLOCK)]
    out = []
    for m in _BARE_URL.finditer(text):
        start, end = m.start(), m.end()
        url = m.group(0).rstrip(".,;:!?»")
        end = start + len(url)
        if any(start < b and a < end for a, b in taken):
            continue
        out.append({"type": AUTOLINK, "offset": start, "length": len(url),
                    "url": url, "isBolder": False, "isNoPreview": False})
    return out


def parse_markup(src):
    """Разметка -> (чистый текст, entities). Без обёртки-параграфа."""
    if not src:
        return "", []
    text, ents = _Parser().run(src)
    ents.extend(autolink(text, ents))
    ents.sort(key=lambda e: (e["offset"], -e["length"]))
    return text, ents


def normalize_dict_list(value):
    """Приводит параметр-массив объектов к списку словарей.

    MCP-клиенты нередко передают массив JSON-СТРОКОЙ, а не списком. Прежде
    такие элементы молча отбрасывались: у mentions метка «@Имя» оставалась
    обычным текстом, человек не получал уведомления и не понимал почему;
    у styles так же терялось форматирование.
    """
    if not value:
        return []
    if isinstance(value, (str, bytes)):
        try:
            value = json.loads(value)
        except ValueError:
            return []
    if isinstance(value, dict):
        value = [value]
    out = []
    for item in value or []:
        if isinstance(item, (str, bytes)):
            try:
                item = json.loads(item)
            except ValueError:
                continue
        if isinstance(item, dict):
            out.append(item)
    return out


# Историческое имя: mentions были первым местом, где вылез дефект.
normalize_mentions = normalize_dict_list


def mention_entities(chat_hash, text, mentions):
    """Упоминания -> (текст, entities).

    Метка ищется от позиции предыдущего совпадения, поэтому несколько
    одинаковых меток («@Имя и @Имя») получают разные offset. Прежде все
    указывали на первое вхождение, и второй участник не тегался.
    Метку, которой нет в тексте, дописываем в конец.
    """
    entities = []
    mentions = normalize_dict_list(mentions)
    if not mentions:
        return text, entities

    cursor = {}  # метка -> позиция, с которой продолжать поиск
    for item in mentions:
        if not isinstance(item, dict):
            continue
        user_hash = item.get("user_hash") or item.get("hash")
        if not user_hash:
            continue
        label = item.get("text") or "@"
        start = text.find(label, cursor.get(label, 0))
        if start < 0:
            if text and not text.endswith((" ", "\n")):
                text += " "
            start = len(text)
            text += label
        cursor[label] = start + len(label)
        entities.append({
            "type": "MENTION",
            "id": user_hash,
            "mentionType": "allChat" if user_hash == "all" else "contact",
            "chatHash": chat_hash,
            "offset": start,
            "length": len(label),
        })
    return text, entities


def _escape_entity_text(entity):
    """Экранирует текстовые поля внутри entity, не трогая offset и length."""
    out = dict(entity)
    if "lines" in out and isinstance(out["lines"], list):
        out["lines"] = [escape_angle(str(x)) for x in out["lines"]]
    if "list" in out and isinstance(out["list"], list):
        items = []
        for it in out["list"]:
            it = dict(it) if isinstance(it, dict) else it
            if isinstance(it, dict) and isinstance(it.get("content"), dict):
                content = dict(it["content"])
                if "text" in content:
                    content["text"] = escape_angle(str(content["text"]))
                it["content"] = content
            items.append(it)
        out["list"] = items
    if "message" in out and isinstance(out["message"], str):
        out["message"] = escape_angle(out["message"])
    return out


def content_json(text, entities=None):
    """Тело сообщения в нативном формате Lenza.

    Здесь и только здесь текст экранируется: серверный санитайзер иначе
    вырежет «<String>» прямо из JSON-строки и обрежет сообщение. Offset
    при этом считается по ЧИСТОМУ, неэкранированному тексту — клиент Lenza
    расшифровывает сущности перед разметкой, — но переводится в UTF-16
    units (см. to_u16_offsets), потому что именно в них мерит клиент.

    Параграф добавляется РОВНО здесь и один раз. Прежде его создавали и
    парсер, и эта функция — в каждом сообщении было две одинаковые entity.
    """
    ents = [{"type": PARAGRAPH, "offset": 0, "length": len(text)}]
    if entities:
        ents.extend(entities)
    ents = to_u16_offsets(text, ents)
    return json.dumps({"text": escape_angle(text),
                       "entities": [_escape_entity_text(e) for e in ents],
                       "version": 2},
                      ensure_ascii=False)


def build_content(chat_hash, text, mentions=None):
    """Разметка + упоминания -> (чистый текст, JSON content) для отправки."""
    clean, ents = parse_markup(text)
    clean, mention_ents = mention_entities(chat_hash, clean, mentions)
    return clean, content_json(clean, ents + mention_ents)
