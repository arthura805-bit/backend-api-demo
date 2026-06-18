"""backend-api-demo — a tiny read-only FastAPI service over an in-memory dataset.

Demonstrates clean API design: a health endpoint, a read-only records endpoint,
and a single-record lookup — no database, no writes, no external state.

Run:
    pip install -r requirements.txt
    uvicorn app:app --reload
    # then GET http://127.0.0.1:8000/health  and  /records
"""
from __future__ import annotations

from fastapi import FastAPI, HTTPException

app = FastAPI(title="backend-api-demo", version="1.0.0")

# A small, synthetic, in-memory dataset (read-only).
_RECORDS: list[dict[str, object]] = [
    {"id": 1, "name": "alpha", "status": "ok"},
    {"id": 2, "name": "bravo", "status": "ok"},
    {"id": 3, "name": "charlie", "status": "degraded"},
]


@app.get("/health")
def health() -> dict[str, object]:
    """Liveness/readiness probe."""
    return {"status": "ok", "records": len(_RECORDS)}


@app.get("/records")
def list_records() -> dict[str, object]:
    """Return all records (read-only)."""
    return {"count": len(_RECORDS), "items": _RECORDS}


@app.get("/records/{record_id}")
def get_record(record_id: int) -> dict[str, object]:
    """Return a single record by id, or 404."""
    for rec in _RECORDS:
        if rec["id"] == record_id:
            return rec
    raise HTTPException(status_code=404, detail=f"record {record_id} not found")
