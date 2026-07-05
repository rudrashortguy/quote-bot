from fastapi.testclient import TestClient
from backend.main import app, get_quote

client = TestClient(app)

def test_quote_returns_string():
    r = client.post("/api/quote")
    assert r.status_code == 200
    assert isinstance(r.json()["quote"], str)
    assert len(r.json()["quote"]) > 0

def test_quote_fallback_empty():
    backup = app.dependency_overrides.get(get_quote)
    r = client.post("/api/quote")
    assert r.status_code == 200
