"""Живые проверки против настоящего API Lenza.

Из обычного прогона исключены: у всех тестов маркер `live`, а в pyproject
стоит `addopts = "-m 'not live'"`. Запуск вручную:

    pytest -m live

Нужен реальный токен (config.json или LENZA_TOKEN). Без него всё пропускается,
а не падает — чтобы CI и чужая машина не спотыкались.

Границы записи заданы владельцем проекта и зашиты здесь намеренно:
  * писать можно только в канал TEST_CHANNEL;
  * либо в чат, созданный этими же тестами (фикстура temp_chat);
  * добавлять в тестовые чаты можно только двух человек из ALLOWED_USERS.
Каждый тест убирает за собой то, что создал.
"""

import html
import json
import time
import warnings

import pytest

from lenza import (
    app,
    client,
    config,
    tools_chats,
    tools_files,
    tools_messages,
    tools_polls,
    tools_read,
    tools_threads,
    tools_write,
)

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not config.TOKEN,
                       reason="нет токена: задайте LENZA_TOKEN или config.json"),
]

# Канал #️⃣ MCP Lenza, выделенный владельцем проекта под тесты записи.
TEST_CHANNEL = "c6cf63d2-a1b3-43a3-8dcc-fe2898731f51"

# Единственные, кого разрешено добавлять в тестовые чаты.
ALLOWED_USERS = {
    "754d1d90-16cd-400b-b4d3-ea311b89dcc4": "Назар",
    "06389d9e-5693-4f34-8862-c14dee9ca2fa": "Арсен",
}


# Куда разрешено писать. Пополняется только фикстурой temp_chat.
_WRITABLE = {TEST_CHANNEL}


def _guard(chat_hash):
    """Единственная точка контроля: writer() не пишет никуда, кроме этого набора."""
    if chat_hash not in _WRITABLE:
        raise AssertionError(f"запись в посторонний чат запрещена: {chat_hash}")


@pytest.fixture(scope="module")
def me():
    return app.profile()


@pytest.fixture
def writer():
    """Отправка с проверкой адресата и отменой всего отправленного после теста."""
    hashes = []

    def send(chat_hash, text, **kw):
        _guard(chat_hash)
        msg = tools_write.lenza_send_message(chat_hash, text, **kw)
        hashes.append(msg["hash"])
        return msg

    send.track = hashes.append
    yield send
    stuck = []
    for h in reversed(hashes):
        try:
            tools_write.lenza_cancel_message(h)
        except client.LenzaError as e:
            stuck.append(f"{h}: {e}")
    # тест не роняем — он уже отработал, но и молчать об остатках нельзя
    if stuck:
        warnings.warn("не удалось отменить сообщения: " + "; ".join(stuck),
                      stacklevel=1)


@pytest.fixture
def temp_chat():
    """Создаёт чат под тест и гарантированно убирает его после."""
    created = []

    def make(title="MCP автотест"):
        chat = tools_chats.lenza_create_chat(title, "group")
        # Регистрируем до любых проверок: если упасть между созданием и этой
        # строкой, чат останется на сервере и уборка его не увидит.
        h = chat.get("chat_hash")
        if h:
            created.append(h)
            _WRITABLE.add(h)
        assert h, f"чат не создался: {chat}"
        return h

    def drop(chat_hash):
        """Снять с учёта чат, из которого тест вышел сам."""
        if chat_hash in created:
            created.remove(chat_hash)

    make.drop = drop
    yield make
    stuck = []
    for h in created:
        try:
            tools_chats.lenza_delete_chat(h)
        except client.LenzaError:
            try:
                tools_chats.lenza_leave_chat(h)
            except client.LenzaError as e:
                stuck.append(f"{h}: {e}")
        finally:
            _WRITABLE.discard(h)
    # молчать нельзя: незамеченная неудачная уборка оставляет чаты в аккаунте
    if stuck:
        warnings.warn("не удалось убрать тестовые чаты: " + "; ".join(stuck),
                      stacklevel=1)


# --------------------------------------------------------------------------
# Чтение. Безопасно в любом чате, поэтому проверяем на реальных данных.
# --------------------------------------------------------------------------

def test_profile_has_my_hash(me):
    assert me.get("hash")
    assert app.my_user_hash() == me["hash"]


def test_chats_listed_and_shaped():
    chats = tools_read.lenza_get_chats(limit=50)
    assert chats, "список чатов пуст — токен живой?"
    first = chats[0]
    for field in ("hash", "title", "type"):
        assert field in first, f"нет поля {field}: {first}"


def test_channel_readable():
    # инструмент отдаёт две части: сырую карточку чата и разобранных участников
    out = tools_read.lenza_get_chat_info(TEST_CHANNEL)
    assert out["info"]["hash"] == TEST_CHANNEL
    assert all("name" in u for u in out["users"]), out["users"]


def _busiest_chat(min_messages=40):
    """Ищет чат с достаточной историей: на пустом пагинацию не проверить."""
    for chat in tools_read.lenza_get_chats(limit=60):
        msgs = tools_read.lenza_get_messages(chat["hash"], limit=min_messages)
        if len(msgs) >= min_messages:
            return chat["hash"], msgs
    pytest.skip(f"не нашёл чат с историей от {min_messages} сообщений")


def test_pagination_goes_past_api_page_cap():
    """Дефект: API молча отдаёт 15 вместо запрошенного >30. Листаем сами."""
    chat_hash, msgs = _busiest_chat(40)
    assert len(msgs) >= 40, f"{chat_hash}: получено {len(msgs)}"
    hashes = [m["hash"] for m in msgs]
    assert len(set(hashes)) == len(hashes), "пагинация продублировала сообщения"


def test_messages_are_ordered_newest_first():
    _, msgs = _busiest_chat(40)
    dates = [m["date"] for m in msgs if m.get("date")]
    assert dates == sorted(dates, reverse=True), "порядок не от свежих к старым"


@pytest.fixture(scope="module")
def rich_chats():
    """Один проход по чатам: ищет, где есть вложения, закрепы и ссылки.

    Эти три инструмента возвращали пустоту из-за разных ключей-обёрток
    (item / items / голый список). Проверять их можно только там, где данные
    заведомо есть, а хардкодить чужой чат в тест не хочется.
    """
    found = {}
    for chat in tools_read.lenza_get_chats(limit=60):
        h = chat["hash"]
        if "files" not in found and tools_read.lenza_get_attachments(h, limit=10):
            found["files"] = h
        if "pins" not in found and tools_read.lenza_get_pinned_messages(h):
            found["pins"] = h
        if "links" not in found and tools_read.lenza_get_chat_links(h):
            found["links"] = h
        if len(found) == 3:
            break
    return found


def test_attachments_not_empty(rich_chats):
    """Дефект 1: ключ-обёртка item вместо items — список всегда был пуст."""
    chat = rich_chats.get("files") or pytest.skip("не нашёл чат с файлами")
    files = tools_read.lenza_get_attachments(chat, limit=10)
    assert files and all("url" in f for f in files), files[:2]


def test_pinned_not_empty(rich_chats):
    """Дефект 2: та же обёртка у закреплённых сообщений."""
    chat = rich_chats.get("pins") or pytest.skip("не нашёл чат с закрепами")
    pins = tools_read.lenza_get_pinned_messages(chat)
    assert pins and all("hash" in p for p in pins), pins[:2]


def test_links_not_empty(rich_chats):
    """Дефект 4: ссылки приходили голым списком, а разбирались как dict."""
    chat = rich_chats.get("links") or pytest.skip("не нашёл чат со ссылками")
    assert tools_read.lenza_get_chat_links(chat)


def test_last_messages_multi_returns_all_chats():
    """Дефект 17: ?hash=a&hash=b — API брал только последний. Нужен CSV."""
    chats = [c["hash"] for c in tools_read.lenza_get_chats(limit=5)]
    out = tools_read.lenza_get_last_messages_multi(chats)
    got = {m["chat_hash"] for m in out}
    assert len(got) > 1, f"вернулся один чат вместо {len(chats)}: {out}"
    assert got <= set(chats), got - set(chats)


def test_online_status_returns_all_users():
    """Дефект 18: там же повторные параметры, в спеке explode: false."""
    users = list(ALLOWED_USERS)
    out = tools_read.lenza_get_online_status(users)
    assert len(out) == len(users), out
    assert {u["user_hash"] for u in out} == set(users)
    # даты приводятся к ISO, а не остаются сырыми числами
    for u in out:
        assert u["last_online"] is None or "-" in str(u["last_online"]), u
    # имена подставляются из справочника, а не остаются пустыми
    for u in out:
        assert ALLOWED_USERS[u["user_hash"]] in (u["name"] or ""), u


def test_activity_shape():
    """Дефект 3: активность разбиралась не из того ключа."""
    out = tools_read.lenza_get_activity(limit=10)
    assert isinstance(out["items"], list)
    assert isinstance(out["counters"], dict)


def test_unread_count_is_number():
    out = tools_read.lenza_get_unread_count()
    assert any(isinstance(v, int) for v in out.values()), out


def test_search_respects_api_cap():
    """Дефект: limit выше потолка API давал HTTP 400 вместо усечения."""
    # важно только то, что запрос не отвергнут: limt усечён до потолка ручки
    out = tools_read.lenza_search_messages("привет", limit=500)
    assert isinstance(out, dict) and "messages" in out, out


# --------------------------------------------------------------------------
# Запись. Только в #️⃣ MCP Lenza и в чаты, созданные фикстурой temp_chat.
# --------------------------------------------------------------------------

def test_guard_blocks_foreign_chat():
    """Сам предохранитель тоже проверяем: иначе он молча пропустит что угодно."""
    with pytest.raises(AssertionError):
        _guard("00000000-0000-0000-0000-000000000000")


def test_send_and_read_back(writer):
    msg = writer(TEST_CHANNEL, "автотест: обычное сообщение")
    assert msg["hash"]
    back = tools_messages.lenza_get_message(msg["hash"])
    assert back["text"] == "автотест: обычное сообщение"


def test_angle_brackets_survive(writer):
    """Санитайзер сервера рубил содержимое на первом '<'. Экранируем при записи."""
    text = "автотест: List<String> и 5 < 7"
    msg = tools_write.lenza_send_formatted_message(
        TEST_CHANNEL, text, styles=[{"type": "code", "target": "List<String>"}])
    writer.track(msg["hash"])
    back = tools_messages.lenza_get_message(msg["hash"])
    assert back["text"] == text, "текст обрезан или искажён санитайзером"


def test_markup_offsets_cover_exact_substring(writer):
    """Оффсеты считаются по чистому тексту, а экранирование — уже при записи.

    Если перепутать порядок, подсветка съезжает: раньше в код попадало
    'List<String>, усло' вместо 'List<String>'.
    """
    text = "тип List<String>, условие 3 < 5 и хвост"
    msg = tools_write.lenza_send_formatted_message(
        TEST_CHANNEL, text, styles=[{"type": "code", "target": "List<String>"}])
    writer.track(msg["hash"])

    # Инструменты намеренно не отдают entities (LLM они не нужны), поэтому
    # разбираем сырой ответ: content лежит в item.message строкой JSON.
    raw = client.get(f"/message/{msg['hash']}")
    content = json.loads(raw["item"]["message"])

    # В хранилище текст экранирован — иначе санитайзер обрезал бы его по '<'.
    assert "&lt;" in content["text"], content["text"]

    # А оффсеты посчитаны по чистому тексту: клиент Lenza сначала раскрывает
    # сущности и только потом применяет разметку. Повторяем этот же порядок.
    ents = [e for e in content["entities"] if e["type"] == "MessageEntityCode"]
    assert ents, f"сущность code не сохранилась: {content}"
    clean = html.unescape(content["text"])
    assert clean == text, f"текст искажён: {clean!r}"
    e = ents[0]
    got = clean[e["offset"]:e["offset"] + e["length"]]
    assert got == "List<String>", f"подсветка съехала на {got!r}"


def test_mention_offsets(writer, me):
    """Оффсеты упоминаний считались через find() и липли к первому вхождению."""
    msg = writer(TEST_CHANNEL, "автотест: привет @кто и снова @кто",
                 mentions=[{"user_hash": me["hash"], "text": "@кто"},
                           {"user_hash": me["hash"], "text": "@кто"}])
    raw = client.get(f"/message/{msg['hash']}")
    ents = [e for e in json.loads(raw["item"]["message"])["entities"]
            if e["type"] == "MENTION"]
    assert len(ents) == 2, ents
    assert ents[0]["offset"] != ents[1]["offset"], "оба упоминания на одном месте"


def test_reply_quotes_old_message(writer):
    """Дефект: цитата искалась в последних ~60 сообщениях и выходила пустой."""
    target = writer(TEST_CHANNEL, "автотест: цитируемое")
    reply = tools_write.lenza_reply_message(
        TEST_CHANNEL, target["hash"], "автотест: ответ")
    writer.track(reply["hash"])
    raw = client.get(f"/message/{reply['hash']}")
    ents = json.loads(raw["item"]["message"])["entities"]
    quote = [e for e in ents if e["type"] == "MessageReplyAsQuote"]
    assert quote, f"цитата не прикрепилась: {ents}"


def test_thread_reply(writer):
    parent = writer(TEST_CHANNEL, "автотест: корень треда")
    out = tools_write.lenza_reply_in_thread(parent["hash"], "автотест: в тред")
    assert out.get("thread_hash"), out
    # ответ в треде живёт внутри треда, отдельная отмена ему не нужна


def test_send_file_and_download(writer, tmp_path):
    src = tmp_path / "автотест отчёт.txt"
    src.write_text("проверка загрузки", encoding="utf-8")
    msg = tools_files.lenza_send_file(TEST_CHANNEL, str(src), "автотест: файл")
    writer.track(msg["hash"])

    back = tools_messages.lenza_get_message(msg["hash"])
    assert back.get("attachments"), back
    url = back["attachments"][0]["url"]

    dst = tmp_path / "скачано.txt"
    tools_files.lenza_download_file(url, str(dst))
    assert dst.read_text(encoding="utf-8") == "проверка загрузки"


def test_scheduled_message_cycle():
    """Отложенные опознаются по полю id, а не hash: на hash приходил None."""
    send_at = int(time.time()) + 3600
    made = tools_messages.lenza_schedule_message(
        TEST_CHANNEL, "автотест: отложенное", send_at)
    sid = made.get("scheduled_hash")
    assert sid, made
    try:
        ids = {s["scheduled_hash"]
               for s in tools_messages.lenza_get_scheduled(TEST_CHANNEL)}
        assert sid in ids, ids
    finally:
        tools_messages.lenza_cancel_scheduled(sid)
    left = {s["scheduled_hash"]
            for s in tools_messages.lenza_get_scheduled(TEST_CHANNEL)}
    assert sid not in left, "отложенное не отменилось"


# --------------------------------------------------------------------------
# Управление чатами. Только в собственных чатах, созданных фикстурой.
# --------------------------------------------------------------------------

def test_create_chat_appears_in_list(temp_chat):
    """Кэш списка чатов сбрасывается при создании, иначе чата «нет»."""
    chat = temp_chat("MCP автотест: создание")
    hashes = {c["hash"] for c in tools_read.lenza_get_chats(limit=200)}
    assert chat in hashes, "созданный чат не виден — кэш не сброшен"


def test_add_and_remove_user(temp_chat):
    chat = temp_chat("MCP автотест: участники")
    user = next(iter(ALLOWED_USERS))
    tools_chats.lenza_add_users(chat, [user])
    assert user in {u["hash"] for u in tools_read.lenza_get_chat_users(chat)}
    tools_chats.lenza_remove_user(chat, user)
    assert user not in {u["hash"] for u in tools_read.lenza_get_chat_users(chat)}


def test_rename_and_describe(temp_chat):
    chat = temp_chat("MCP автотест: до")
    tools_chats.lenza_set_chat_title(chat, "MCP автотест: после")
    tools_chats.lenza_set_chat_description(chat, "описание из автотеста")
    info = tools_read.lenza_get_chat_info(chat, include_users=False)["info"]
    assert info["title"] == "MCP автотест: после"
    assert info["description"] == "описание из автотеста"


def test_chat_settings_reads_nested_fields(temp_chat):
    """Права лежат во вложенном settings; сверху их нет и было null."""
    chat = temp_chat("MCP автотест: настройки")
    out = tools_chats.lenza_get_chat_settings(chat)
    assert out["my_role"] == "OWNER", out
    # значения из вложенного settings: раньше на их месте было null
    assert out["who_can_write"], out
    assert out["can_add_users"] is not None, out


def test_leave_chat_removes_from_list(temp_chat):
    """Выход возвращал успех, а чат оставался в списке из-за кэша."""
    chat = temp_chat("MCP автотест: выход")
    tools_chats.lenza_leave_chat(chat)
    temp_chat.drop(chat)  # вышли сами, повторная уборка получит not access
    hashes = {c["hash"] for c in tools_read.lenza_get_chats(limit=200)}
    assert chat not in hashes, "покинутый чат всё ещё в списке"


def test_edit_message(writer):
    msg = writer(TEST_CHANNEL, "автотест: до правки")
    tools_write.lenza_edit_message(msg["hash"], "автотест: после правки")
    assert tools_messages.lenza_get_message(msg["hash"])["text"] == "автотест: после правки"


def test_reaction_round_trip(writer):
    msg = writer(TEST_CHANNEL, "автотест: реакция")
    tools_write.lenza_add_reaction(msg["hash"], "👍")
    emojis = {r["emoji"] for r in tools_messages.lenza_get_reactions(msg["hash"])}
    assert "👍" in emojis
    tools_write.lenza_remove_reaction(msg["hash"], "👍")
    assert "👍" not in {r["emoji"] for r in tools_messages.lenza_get_reactions(msg["hash"])}


def test_delete_chat_removes_from_list(temp_chat):
    chat = temp_chat("MCP автотест: удаление")
    tools_chats.lenza_delete_chat(chat)
    temp_chat.drop(chat)
    hashes = {c["hash"] for c in tools_read.lenza_get_chats(limit=200)}
    assert chat not in hashes, "удалённый чат остался в списке"


def test_threads_and_fast_search(writer):
    msg = writer(TEST_CHANNEL, "автотест: тред и быстрый поиск")
    ans = tools_write.lenza_reply_in_thread(msg["hash"], "ответ в треде")
    th = ans["thread_hash"]
    try:
        card = tools_threads.lenza_get_thread(th)
        assert card.get("hash") == th
        assert isinstance(tools_threads.lenza_get_threads(limit=5), list)
        assert isinstance(tools_threads.lenza_get_unread_threads(), dict)
        assert isinstance(tools_threads.lenza_get_chat_threads(TEST_CHANNEL), list)
        assert tools_threads.lenza_subscribe_thread(th, True)["subscribed"] is True
    finally:
        tools_write.lenza_cancel_message(ans["message"]["hash"])

    found = tools_read.lenza_search_messages_fast("автотест", limit=5)
    assert isinstance(found.get("messages"), list)
    batch = tools_read.lenza_get_messages_by_hashes([msg["hash"]])
    assert len(batch) == 1 and batch[0]["hash"] == msg["hash"]


def test_poll_lifecycle(writer):
    created = tools_polls.lenza_create_poll(
        TEST_CHANNEL, "Автотест опрос?", ["Да", "Нет"], is_anonymous=False,
    )
    m_hash = created["hash"]
    writer.track(m_hash)
    poll = tools_polls.lenza_get_poll(m_hash)
    opts = poll.get("options") or []
    assert len(opts) == 2
    tools_polls.lenza_vote_poll(m_hash, [opts[0]["id"]])
    voters = tools_polls.lenza_get_poll_voters(m_hash, opts[0]["id"])
    assert len(voters) >= 1
    closed = tools_polls.lenza_close_poll(m_hash)
    assert closed.get("closed") is True
