# Feature	Threading	Asyncio
# Execution	Multiple threads	 |.  Event loop
# Concurrency	Thread scheduling	 |.  Cooperative scheduling
# I/O	Blocking calls possible	|.   Non-blocking async I/O
# CPU-heavy work	GIL limitation	|.  Also needs separate CPU execution strategy
# Best use	Blocking I/O libraries	|.  Large numbers of async I/O tasks

import asyncio
async def task(name):
    print(f"{name} started")
    await asyncio.sleep(2)
    print(f"{name} completed")
async def main():
    await asyncio.gather(
        task("A"),
        task("B"),
        task("C")
    )

asyncio.run(main())