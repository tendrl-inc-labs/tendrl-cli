from tendrl_cli import http


def _warnings(monkeypatch, base, token="t"):
    seen = []
    monkeypatch.setattr(http, "warn", seen.append)
    monkeypatch.setattr(http, "_warned_plain_http", False)
    http.Client("contact", base=base, token=token)
    http.Client("contact", base=base, token=token)
    return seen


def test_plain_http_to_another_machine_warns_once(monkeypatch):
    assert len(_warnings(monkeypatch, "http://platform.example")) == 1


def test_https_loopback_and_anonymous_are_quiet(monkeypatch):
    for base in ("https://platform.example", "http://127.0.0.1:8080", "http://localhost"):
        assert _warnings(monkeypatch, base) == []
    assert _warnings(monkeypatch, "http://platform.example", token=None) == []
