"""Файловые инструменты: двухшаговая загрузка, отправка, скачивание.

Загрузка идёт на файловый сервер отдельным multipart-запросом без
авторизации, поэтому сеть здесь заглушается целиком.
"""

import pytest

from lenza import client, tools_files


class FakeResponse:
    def __init__(self, status=200, payload=None, text=None, chunks=None):
        self.status_code = status
        self._payload = payload
        self.text = text if text is not None else str(payload)
        self._chunks = chunks or []

    def json(self):
        if self._payload is None:
            raise ValueError("не JSON")
        return self._payload

    def iter_content(self, chunk_size=None):
        return iter(self._chunks)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


UPLOADED = {"response": {"id": "att-1", "name": "f.txt", "size": 5,
                         "type": "TEXT", "mime_type": "text/plain",
                         "url": "https://storage/f.txt"}}


@pytest.fixture
def sample(tmp_path):
    f = tmp_path / "f.txt"
    f.write_text("привет", encoding="utf-8")
    return str(f)


@pytest.fixture
def stub(monkeypatch):
    """Заглушка обоих шагов: выдача ссылки и загрузка на файловый сервер."""
    posts = []

    def fake_get(path, params=None):
        assert path == "/file/server/upload"
        assert params["server"] == "MESSAGE_FILE"
        return {"url": "https://storage/upload/slot", "limit_size": 1000}

    def fake_post(url, **kw):
        posts.append((url, kw))
        return FakeResponse(payload=UPLOADED)

    monkeypatch.setattr(client, "get", fake_get)
    monkeypatch.setattr(tools_files.requests, "post", fake_post)
    return posts


def test_upload_returns_attachment_id(stub, sample):
    out = tools_files.lenza_upload_file(sample)
    assert out["attachment_id"] == "att-1"
    assert out["size"] == 5
    assert len(stub) == 1  # один запрос на файловый сервер


def test_upload_rejects_missing_file(stub):
    with pytest.raises(client.LenzaError, match="не найден"):
        tools_files.lenza_upload_file("нет-такого.txt")


def test_upload_checks_server_size_limit(monkeypatch, sample):
    monkeypatch.setattr(client, "get", lambda p, params=None: {
        "url": "https://storage/slot", "limit_size": 2})
    with pytest.raises(client.LenzaError, match="превышает предел"):
        tools_files.lenza_upload_file(sample)


def test_upload_fails_loudly_without_slot(monkeypatch, sample):
    monkeypatch.setattr(client, "get", lambda p, params=None: {})
    with pytest.raises(client.LenzaError, match="ссылку для загрузки"):
        tools_files.lenza_upload_file(sample)


def test_upload_reports_non_json_answer(monkeypatch, sample):
    monkeypatch.setattr(client, "get", lambda p, params=None: {
        "url": "https://storage/slot"})
    monkeypatch.setattr(tools_files.requests, "post",
                        lambda url, **kw: FakeResponse(502, text="Bad Gateway"))
    with pytest.raises(client.LenzaError, match="не-JSON"):
        tools_files.lenza_upload_file(sample)


def test_upload_reports_server_error_code(monkeypatch, sample):
    monkeypatch.setattr(client, "get", lambda p, params=None: {
        "url": "https://storage/slot"})
    monkeypatch.setattr(tools_files.requests, "post", lambda url, **kw:
                        FakeResponse(400, payload={"errCode": "FILE_0017"}))
    with pytest.raises(client.LenzaError, match="FILE_0017"):
        tools_files.lenza_upload_file(sample)


def test_send_file_attaches_upload(stub, sample, monkeypatch):
    sent = {}

    def fake_send(chat_hash, text, attachment_hashes=None, mentions=None):
        sent.update(chat=chat_hash, text=text, att=attachment_hashes)
        return {"hash": "m-1"}

    monkeypatch.setattr(tools_files, "lenza_send_message", fake_send)
    out = tools_files.lenza_send_file("CH", sample, "подпись")
    assert sent["att"] == ["att-1"]
    assert sent["text"] == "подпись"
    assert out["attachments"] == [{"name": "f.txt", "size": 5}]


def test_send_file_supports_several_paths(stub, tmp_path, monkeypatch):
    a, b = tmp_path / "a.txt", tmp_path / "b.txt"
    a.write_text("a", encoding="utf-8")
    b.write_text("b", encoding="utf-8")
    monkeypatch.setattr(tools_files, "lenza_send_message",
                        lambda *args, **kw: {"hash": "m-2"})
    out = tools_files.lenza_send_file("CH", f"{a}|{b}")
    assert len(out["attachments"]) == 2
    assert len(stub) == 2


def test_send_file_rejects_empty_path(stub):
    with pytest.raises(client.LenzaError, match="Не указан путь"):
        tools_files.lenza_send_file("CH", "   ")


def test_download_writes_file(monkeypatch, tmp_path):
    monkeypatch.setattr(tools_files.requests, "get", lambda url, **kw:
                        FakeResponse(chunks=[b"abc", b"de"]))
    target = tmp_path / "out.bin"
    out = tools_files.lenza_download_file("https://storage/x.bin", str(target))
    assert out["size"] == 5
    assert target.read_bytes() == b"abcde"


def test_download_into_directory_keeps_name(monkeypatch, tmp_path):
    monkeypatch.setattr(tools_files.requests, "get", lambda url, **kw:
                        FakeResponse(chunks=[b"z"]))
    out = tools_files.lenza_download_file(
        "https://storage/message-file/отчёт.pdf?v=1", str(tmp_path))
    assert out["saved_to"].endswith("отчёт.pdf")


def test_download_rejects_non_https(tmp_path):
    with pytest.raises(client.LenzaError, match="https"):
        tools_files.lenza_download_file("ftp://x/y", str(tmp_path))


def test_download_reports_http_error(monkeypatch, tmp_path):
    monkeypatch.setattr(tools_files.requests, "get",
                        lambda url, **kw: FakeResponse(404))
    with pytest.raises(client.LenzaError, match="404"):
        tools_files.lenza_download_file("https://storage/x",
                                        str(tmp_path / "f.bin"))


def test_download_rejects_missing_directory(tmp_path):
    with pytest.raises(client.LenzaError, match="Папка не существует"):
        tools_files.lenza_download_file("https://storage/x",
                                        str(tmp_path / "нет" / "f.bin"))
