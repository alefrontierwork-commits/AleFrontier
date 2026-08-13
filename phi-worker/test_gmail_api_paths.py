import gmail_api


def test_local_credentials_file_is_preferred(tmp_path, monkeypatch):
    credentials = tmp_path / "credentials.json"
    credentials.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(gmail_api, "__file__", str(tmp_path / "gmail_api.py"))
    monkeypatch.delenv("GMAIL_OAUTH_CREDENTIALS", raising=False)
    found, _token = gmail_api._paths()
    assert found == credentials
