# FastAPI Blocking Event Loop Demo

Minimal reproducible benchmark comparing synchronous vs. asynchronous FastAPI endpoints under concurrent load.

## Setup

```bash
pip install -r requirements.txt
```

## Run

Terminal 1 — start the FastAPI server:

```bash
uvicorn app:app --host 127.0.0.1 --port 8000
```

Terminal 2 — run the 10-request concurrency benchmark:

```bash
python benchmark.py
```

## Endpoints Tested

- `/sync-def`: Regular `def` route calling blocking `time.sleep(1)` (offloaded to AnyIO's threadpool by FastAPI).
- `/async-blocking`: `async def` route calling blocking `time.sleep(1)` directly (blocks the event loop).
- `/async-proper`: `async def` route using `await asyncio.sleep(1)`.
- `/async-threadpool`: `async def` route offloading blocking work via `await run_in_threadpool(...)`.
