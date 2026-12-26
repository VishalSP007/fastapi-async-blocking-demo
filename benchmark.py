import asyncio
import time
import httpx

BASE_URL = "http://127.0.0.1:8000"
CONCURRENT_REQUESTS = 10


async def hit_endpoint(client: httpx.AsyncClient, path: str) -> int:
    response = await client.get(f"{BASE_URL}{path}", timeout=30.0)
    return response.status_code


async def benchmark_route(path: str) -> None:
    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        tasks = [hit_endpoint(client, path) for _ in range(CONCURRENT_REQUESTS)]
        statuses = await asyncio.gather(*tasks)
        elapsed = time.perf_counter() - start
        print(f"{path:<20} | {CONCURRENT_REQUESTS} concurrent reqs | {elapsed:.2f}s | statuses={set(statuses)}")


async def main() -> None:
    print(f"Running {CONCURRENT_REQUESTS} concurrent requests per endpoint...\n")
    for route in ["/sync-def", "/async-blocking", "/async-proper", "/async-threadpool"]:
        await benchmark_route(route)


if __name__ == "__main__":
    asyncio.run(main())
