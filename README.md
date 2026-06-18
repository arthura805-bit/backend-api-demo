# backend-api-demo

A tiny **read-only FastAPI service** over a synthetic in-memory dataset — no
database, no writes, no external state. Demonstrates clean API boundaries.

## Endpoints
- `GET /health` — liveness probe (`{"status": "ok", "records": N}`)
- `GET /records` — all records (read-only)
- `GET /records/{id}` — one record, or `404`

## Project layout
```
app.py             # FastAPI app + in-memory dataset
tests/test_app.py  # pytest API tests (skip cleanly if FastAPI absent)
requirements.txt   # fastapi, uvicorn, httpx, pytest
```

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --reload
# GET http://127.0.0.1:8000/health
python -m pytest          # API tests (skipped if FastAPI/httpx not installed)
```

## Notes
Read-only by design: only `GET` routes exist, and the dataset is a fixed
in-memory list — there is no write path through the public surface. Synthetic
data only; no proprietary code or data.

## License
MIT — see [LICENSE](LICENSE).
