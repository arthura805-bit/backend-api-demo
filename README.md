# backend-api-demo

A tiny **read-only FastAPI service** over a synthetic in-memory dataset — no
database, no writes, no external state. Demonstrates clean API boundaries.

## What this demonstrates
- **Read-only API design** — only `GET` routes; the dataset is a fixed in-memory
  list, so there is no write path through the public surface.
- **Clear endpoints** — health probe, list, and single-record lookup with `404`.
- **Testable** — API tests via FastAPI's `TestClient`.

## Endpoints
- `GET /health` — liveness probe (`{"status": "ok", "records": N}`)
- `GET /records` — all records (read-only)
- `GET /records/{id}` — one record, or `404`

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --reload
# then GET http://127.0.0.1:8000/health  and  /records
```

## Run tests
```bash
pip install -r requirements.txt   # fastapi + httpx needed for the test client
python -m pytest                  # tests skip cleanly if FastAPI/httpx absent
```

## Scope
A focused demonstration of a safe, read-only API boundary. Synthetic data only,
no database. Not a product, not a benchmark.

## License
MIT — see [LICENSE](LICENSE).
