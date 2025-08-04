# tests/test_basic.py

import json
from app.main import app

def test_health_check():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert b"OK" in res.data

def test_shorten_valid_url():
    client = app.test_client()
    res = client.post("/api/shorten", json={"url": "https://google.com"})
    assert res.status_code == 201
    data = res.get_json()
    assert "short_code" in data
    assert "short_url" in data

def test_shorten_invalid_url():
    client = app.test_client()
    res = client.post("/api/shorten", json={"url": "not-a-url"})
    assert res.status_code == 400
    assert b"Invalid URL" in res.data

def test_redirect_and_stats():
    client = app.test_client()
    # shorten
    res = client.post("/api/shorten", json={"url": "https://openai.com"})
    code = res.get_json()["short_code"]

    # redirect
    redirect_res = client.get(f"/{code}", follow_redirects=False)
    assert redirect_res.status_code == 302
    assert redirect_res.headers["Location"] == "https://openai.com"

    # stats
    stats_res = client.get(f"/api/stats/{code}")
    stats = stats_res.get_json()
    assert stats["url"] == "https://openai.com"
    assert stats["clicks"] >= 1
    assert "created_at" in stats
