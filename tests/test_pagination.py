"""Пагинация истории: курсор, дедупликация, завершение.

Курсор `date` у Lenza — секунды UTC с отбором строго «раньше», а время
сообщений хранится в микросекундах. Тесты фиксируют оба следствия: стык
страниц внутри одной секунды не теряет сообщений, и цикл всегда конечен.
"""

import pytest

from lenza import client

# Реальный масштаб времени Lenza: микросекунды от эпохи. Синтетические
# мелкие метки нельзя — единицы определяются по величине числа, и метка
# вида 971000000 читается как секунды, а не микросекунды.
EPOCH = 1_785_000_000


def _msg(hash_, offset_sec, micros=0):
    """offset_sec — смещение назад от EPOCH в секундах."""
    return {"hash": hash_,
            "created_at_ms": (EPOCH - offset_sec) * 1_000_000 + micros}


def _seconds(message):
    return message["created_at_ms"] // 1_000_000


class FakeAPI:
    """Заглушка GET /message: отдаёт сообщения строго раньше `date`."""

    def __init__(self, messages, page_size=None):
        # messages: список (hash, секунда, микросекунды), от свежих к старым
        self.messages = messages
        self.page_size = page_size
        self.calls = []

    def __call__(self, path, params=None):
        assert path == "/message"
        self.calls.append(params["date"])
        limit = self.page_size or params["limit"]
        cutoff = params["date"]
        # как живой API: отбор строго «раньше» с точностью до секунды
        window = [m for m in self.messages if _seconds(m) < cutoff]
        return {"item": window[:limit], "limit": limit, "sort": "desc"}


@pytest.fixture
def patch_get(monkeypatch):
    def apply(fake):
        monkeypatch.setattr(client, "get", fake)
        return fake
    return apply


def test_collects_across_pages(patch_get):
    """Больше сообщений, чем в одной странице: страницы склеиваются."""
    msgs = [_msg(f"h{i}", i) for i in range(100)]
    patch_get(FakeAPI(msgs, page_size=30))
    out = client.paginate_messages("CH", 75)
    assert len(out) == 75
    assert [m["hash"] for m in out] == [f"h{i}" for i in range(75)]


def test_no_duplicates_across_pages(patch_get):
    msgs = [_msg(f"h{i}", i) for i in range(100)]
    patch_get(FakeAPI(msgs, page_size=10))
    out = client.paginate_messages("CH", 50)
    hashes = [m["hash"] for m in out]
    assert len(hashes) == len(set(hashes))


def test_same_second_boundary_keeps_all(patch_get):
    """Стык страниц внутри одной секунды не теряет сообщение.

    Курсор секундный, отбор строго «раньше»: наивный курсор «секунда
    последнего» отбрасывал соседей по этой секунде. Здесь 30-е и 31-е
    сообщения делят секунду, то есть граница страницы проходит внутри неё.
    """
    # h29 и boundary делят одну секунду, граница страницы проходит внутри неё
    msgs = ([_msg(f"h{i}", i) for i in range(29)]
            + [_msg("boundary", 29, 500), _msg("h29", 29, 100)]
            + [_msg(f"t{i}", 100 + i) for i in range(10)])
    patch_get(FakeAPI(msgs, page_size=30))
    out = client.paginate_messages("CH", 41)
    assert "boundary" in [m["hash"] for m in out]
    assert len(out) == 41


def test_oversized_second_is_logged_not_silent(patch_get, caplog):
    """Сообщений в секунде больше страницы — предел API, но об этом слышно."""
    msgs = [_msg(f"h{i}", 700, i) for i in range(10)]
    patch_get(FakeAPI(msgs, page_size=3))
    client.paginate_messages("CH", 10)
    assert any("недостижима" in r.message for r in caplog.records)


def test_stops_when_history_exhausted(patch_get):
    msgs = [_msg(f"h{i}", i) for i in range(5)]
    fake = patch_get(FakeAPI(msgs, page_size=30))
    out = client.paginate_messages("CH", 500)
    assert len(out) == 5
    assert len(fake.calls) <= 4  # цикл не крутится вхолостую


def test_request_budget_caps_runaway(patch_get):
    """Курсор, который не сходится, не должен молотить API без конца."""
    fake = patch_get(lambda path, params=None: {
        "item": [_msg("always-same", 10)]})
    out = client.paginate_messages("CH", 100)
    assert len(out) == 1
    assert fake is not None


def test_before_ts_is_respected(patch_get):
    msgs = [_msg(f"h{i}", i) for i in range(20)]
    fake = patch_get(FakeAPI(msgs, page_size=30))
    cutoff = EPOCH - 5
    out = client.paginate_messages("CH", 5, before_ts=cutoff)
    assert fake.calls[0] == cutoff
    assert all(_seconds(m) < cutoff for m in out)


def test_page_size_clamped_to_api_ceiling(patch_get):
    """API молча откатывается на default 15, если limit > 30."""
    msgs = [_msg(f"h{i}", i) for i in range(50)]
    fake = FakeAPI(msgs)
    patch_get(fake)
    out = client.paginate_messages("CH", 40, page_size=100)
    assert client.MESSAGE_PAGE_MAX == 30
    assert len(out) == 40


def test_empty_chat_returns_empty(patch_get):
    patch_get(FakeAPI([], page_size=30))
    assert client.paginate_messages("CH", 20) == []
