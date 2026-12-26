import asyncio
import time
from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool

app = FastAPI()


def blocking_io_work(seconds: float = 1.0) -> str:
    time.sleep(seconds)
    return "done"


@app.get("/sync-def")
def sync_route():
    blocking_io_work(1.0)
    return {"route": "sync-def", "status": "ok"}


@app.get("/async-blocking")
async def async_blocking_route():
    blocking_io_work(1.0)
    return {"route": "async-blocking", "status": "ok"}


@app.get("/async-proper")
async def async_proper_route():
    await asyncio.sleep(1.0)
    return {"route": "async-proper", "status": "ok"}


@app.get("/async-threadpool")
async def async_threadpool_route():
    await run_in_threadpool(blocking_io_work, 1.0)
    return {"route": "async-threadpool", "status": "ok"}
