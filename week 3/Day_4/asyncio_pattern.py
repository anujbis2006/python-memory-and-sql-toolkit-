
import asyncio


# ----------------------------------
# 1. GATHER + ERROR HANDLING
# ----------------------------------

async def fetch_data(name, fail=False):
    await asyncio.sleep(1)
    if fail:
        raise ValueError(f"{name} failed")
    return f"{name} successful"


async def gather_example():
    print("\n--- GATHER EXAMPLE ---")
    results = await asyncio.gather(
        fetch_data("Products"),
        fetch_data("User"),
        fetch_data("Offers", fail=True),
        return_exceptions=True
    )
    for result in results:
        if isinstance(result, Exception):
            print("ERROR:", result)
        else:
            print("SUCCESS:", result)


# ----------------------------------
# 2. CANCELLATION
# ----------------------------------

async def long_task():
    try:
        print("\nTask started")
        await asyncio.sleep(10)
        print("Task completed")
    except asyncio.CancelledError:
        print("Task cancelled")
        raise
    finally:
        print("Cleanup completed")


async def cncellation_example():
    print("\n--- CANCELLATION ---")
    task = asyncio.create_task(long_task())
    await asyncio.sleep(1)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("Cancellation handled by main")


# ----------------------------------
# 3. PRODUCER / CONSUMER
# ----------------------------------

async def producer(queue):
    for i in range(1, 6):
        order = f"Order-{i}"
        await queue.put(order)
        print("Produced:", order)


async def consumer(queue):
    while True:
        order = await queue.get()
        try:
            print("Processing:", order)
            await asyncio.sleep(1)
            print("Completed:", order)
        finally:
            queue.task_done()


async def queue_example():
    print("\n--- QUEUE EXAMPLE ---")
    queue = asyncio.Queue()
    worker = asyncio.create_task(
        consumer(queue)
    )
    await producer(queue)
    await queue.join()
    worker.cancel()
    await asyncio.gather(
        worker,
        return_exceptions=True
    )


# ----------------------------------
# 4. SEMAPHORE
# ----------------------------------

async def fetch_product(product_id, semaphore):
    async with semaphore:
        print("Starting:", product_id)
        await asyncio.sleep(1)
        print("Finished:", product_id)

async def semaphore_example():
    print("\n--- SEMAPHORE EXAMPLE ---")
    semaphore = asyncio.Semaphore(3)
    tasks = [
        fetch_product(i, semaphore)
        for i in range(1, 11)
    ]
    await asyncio.gather(*tasks)


# ----------------------------------
# 5. MAIN
# ----------------------------------

async def main():
    await gather_example()
    await cncellation_example()
    await queue_example()
    await semaphore_example()


if __name__ == "__main__":
    asyncio.run(main())

# OUTPUT:

# --- GATHER EXAMPLE ---
# SUCCESS: Products successful
# SUCCESS: User successful
# ERROR: Offers failed

# --- CANCELLATION ---

# Task started
# Task cancelled
# Cleanup completed
# Cancellation handled by main

# --- QUEUE EXAMPLE ---
# Produced: Order-1
# Produced: Order-2
# Produced: Order-3
# Produced: Order-4
# Produced: Order-5
# Processing: Order-1
# Completed: Order-1
# Processing: Order-2
# Completed: Order-2
# Processing: Order-3
# Completed: Order-3
# Processing: Order-4
# Completed: Order-4
# Processing: Order-5
# Completed: Order-5

# --- SEMAPHORE EXAMPLE ---
# Starting: 1
# Starting: 2
# Starting: 3
# Finished: 1
# Finished: 2
# Finished: 3
# Starting: 4
# Starting: 5
# Starting: 6
# Finished: 4
# Finished: 5
# Finished: 6
# Starting: 7
# Starting: 8
# Starting: 9
# Finished: 7
# Finished: 8
# Finished: 9
# Starting: 10
# Finished: 10