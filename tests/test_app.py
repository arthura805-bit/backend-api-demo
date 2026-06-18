"""Tests for backend-api-demo.

These require FastAPI + a test client (httpx). If they aren't installed the
suite is skipped cleanly rather than failing — install with
``pip install -r requirements.txt`` to run them.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

pytest.importorskip("fastapi", reason="install requirements.txt to run API tests")
pytest.importorskip("httpx", reason="TestClient needs httpx")

from fastapi.testclient import TestClient  # noqa: E402

from app import app  # noqa: E402

client = TestClient(app)


def test_health_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_records_list():
    r = client.get("/records")
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == len(body["items"]) >= 1


def test_record_lookup_found():
    r = client.get("/records/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_record_lookup_404():
    r = client.get("/records/999")
    assert r.status_code == 404
