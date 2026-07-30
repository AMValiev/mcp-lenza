"""HTTP-слой: разбор ошибок, retry, кламп limit. Без реальной сети."""

import json

import pytest
import requests

from lenza import client, config


class FakeResponse:
    def __init__(self, status=200, payload=None, text=None, headers=None):
        self.status_code = status
        self._payload = payload
        if text is None and payload is not None:
            text = json.dumps(payload, ensure_ascii=False)
        self.text = text if text is not None else ""
        self.headers = headers or {}
        self.content = self.text.encode() if self.text else b""

    def json(self):
        if self._payload is None:
            raise ValueError("не JSON")
        return self._payload


@pytest.fixture
def fake_session(monkeypatch):
    """Подменяет сессию списком заготовленных ответов."""
    calls = []

    class Session:
        headers = {}

        def request(self, method, url, **kwargs):
            calls.append((method, url, kwargs))
            item = fake_session.queue.pop(0)
            if isinstance(item, Exception):
                raise item
            return item

    fake_session.queue = []
    fake_session.calls = calls
    monkeypatch.setattr(client, "_get_session", lambda: Session())
    monkeypatch.setattr(client.time, "sleep", lambda s: None)
    return fake_session


def test_unwraps_response_field(fake_session):
    fake_session.queue = [FakeResponse(payload={"response": {"a": 1}})]
    assert client.get("/x") == {"a": 1}


def test_returns_body_without_response_field(fake_session):
    fake_session.queue = [FakeResponse(payload=[1, 2])]
    assert client.get("/x") == [1, 2]


def test_api_error_raised(fake_session):
    fake_session.queue = [FakeResponse(
        status=400, payload={"errCode": "E_BAD", "errMsg": "плохо"})]
    with pytest.raises(client.LenzaError, match="плохо"):
        client.get("/x")


def test_auth_error_type(fake_session):
    fake_session.queue = [FakeResponse(
        status=401, payload={"errCode": "E_AUTH", "errMsg": "нет доступа"})]
    with pytest.raises(client.LenzaAuthError):
        client.get("/x")


def test_not_found_type(fake_session):
    fake_session.queue = [FakeResponse(
        status=404, payload={"errCode": "E_NF", "errMsg": "нет"})]
    with pytest.raises(client.LenzaNotFound):
        client.get("/x")


def test_non_json_body_gives_readable_error(fake_session):
    """Дефект: r.json() падал трейсбеком на HTML от прокси."""
    fake_session.queue = [FakeResponse(status=400, text="<html>bad</html>")]
    with pytest.raises(client.LenzaError, match="HTTP 400"):
        client.get("/x")


def test_non_json_body_on_200(fake_session):
    fake_session.queue = [FakeResponse(status=200, text="<html>ok?</html>")]
    with pytest.raises(client.LenzaError, match="не JSON"):
        client.get("/x")


def test_non_json_retryable_status_exhausts(fake_session):
    """502 — повторяемый статус: после всех попыток внятная ошибка."""
    fake_session.queue = [FakeResponse(status=502, text="<html>502</html>")
                          for _ in range(config.RETRIES)]
    with pytest.raises(client.LenzaError, match="HTTP 502"):
        client.get("/x")


def test_list_body_with_error_status(fake_session):
    """Дефект: при теле-списке и статусе != 200 был AttributeError."""
    fake_session.queue = [FakeResponse(status=400, payload=[{"a": 1}])]
    with pytest.raises(client.LenzaError, match="HTTP 400"):
        client.get("/x")


def test_empty_body_ok(fake_session):
    fake_session.queue = [FakeResponse(status=200)]
    assert client.get("/x") == {}


def test_err_code_zero_is_still_error(fake_session):
    """errCode == 0 не должен проходить как успех из-за проверки на ложность."""
    fake_session.queue = [FakeResponse(
        status=200, payload={"errCode": 0, "errMsg": "ошибка"})]
    with pytest.raises(client.LenzaError):
        client.get("/x")


def test_retry_on_500_then_success(fake_session):
    fake_session.queue = [FakeResponse(status=500, text="oops"),
                          FakeResponse(payload={"response": "ok"})]
    assert client.get("/x") == "ok"
    assert len(fake_session.calls) == 2


def test_retry_on_429(fake_session):
    fake_session.queue = [
        FakeResponse(status=429, text="slow", headers={"Retry-After": "0"}),
        FakeResponse(payload={"response": "ok"})]
    assert client.get("/x") == "ok"


def test_retry_exhausted_raises(fake_session):
    fake_session.queue = [FakeResponse(status=503, text="down")
                          for _ in range(config.RETRIES)]
    with pytest.raises(client.LenzaError, match="HTTP 503"):
        client.get("/x")


def test_network_error_retried_then_raised(fake_session):
    fake_session.queue = [requests.ConnectionError("нет сети")
                          for _ in range(config.RETRIES)]
    with pytest.raises(client.LenzaError, match="Сетевая ошибка"):
        client.get("/x")


def test_network_error_then_success(fake_session):
    fake_session.queue = [requests.ConnectionError("сбой"),
                          FakeResponse(payload={"response": "ok"})]
    assert client.get("/x") == "ok"


def test_no_retry_on_400(fake_session):
    fake_session.queue = [FakeResponse(status=400, payload={"errCode": "E"})]
    with pytest.raises(client.LenzaError):
        client.get("/x")
    assert len(fake_session.calls) == 1


# ---------- raw: не-JSON ответы (CSV экспорта задач) ----------

def test_raw_returns_text(fake_session):
    fake_session.queue = [FakeResponse(text="id;number;\n1;2;\n")]
    assert client.request("GET", "/x", raw=True) == "id;number;\n1;2;\n"


def test_raw_empty_body(fake_session):
    """Экспорт пустого проекта отдаёт пустое тело — это не ошибка."""
    fake_session.queue = [FakeResponse(status=200)]
    assert client.request("GET", "/x", raw=True) == ""


def test_raw_error_status_raises(fake_session):
    fake_session.queue = [FakeResponse(
        status=400, payload={"errCode": "E_BAD", "errMsg": "плохо"})]
    with pytest.raises(client.LenzaError, match="плохо"):
        client.request("GET", "/x", raw=True)


def test_raw_error_envelope_on_200_raises(fake_session):
    """HTTP 200 с конвертом ошибки не должен уходить как «данные»."""
    fake_session.queue = [FakeResponse(
        status=200, payload={"errCode": "E_BAD", "errMsg": "не ваш проект"})]
    with pytest.raises(client.LenzaError, match="не ваш проект"):
        client.request("GET", "/x", raw=True)


def test_raw_json_without_err_code_passes(fake_session):
    """JSON без errCode — законное тело, отдаём текстом как есть."""
    fake_session.queue = [FakeResponse(status=200, payload={"a": 1})]
    assert client.request("GET", "/x", raw=True) == '{"a": 1}'


# ---------- clamp ----------

@pytest.mark.parametrize("value,expected", [
    (200, 50), (10, 10), (50, 50), (0, 1), (-5, 1),
    (None, 20), ("мусор", 20), ("30", 30),
])
def test_clamp(value, expected):
    assert client.clamp(value, default=20, maximum=50) == expected
