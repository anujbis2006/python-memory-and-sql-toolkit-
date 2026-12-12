# Python Asyncio_basics
# Asyncio is a Python library used to write concurrent 
# code using the async/await syntax, particularly useful for I/O-bound operations.

# Approach A — Synchronous
# Waiter pizza banne tak kitchen ke bahar khada rahega. 
# Jab pizza ready hoga, tab doosre customer ka order lega.

# Approach B — Asynchronous
# Waiter kitchen ko pizza ka order dega aur jab pizza ban
#  raha hoga, tab doosre customers ke orders lene chala jayega.

# why we need Asyncio?

# ek user request aati has aur bakend ko:
# 1. Database se data fetch karna hai.
#2. kisi external API ko call karna ha 
#3. Payment service ka response wair karna hai .
#4. User ko response return karna hai 

# in operations mein time lagta hai aur agar hum synchronous 
# approach use karenge toh server ka response time increase ho jayega.

# SO, thats whyif one task is waiting for some I/O operation to complete, 
# the event loop can switch to another task that is ready to run, making 
# efficient use of time and resources.


import asyncio
import time


# Simulate an API request
async def fake_request(request_id, delay=2):
    print(f"Request {request_id} started")
    await asyncio.sleep(delay)
    print(f"Request {request_id} completed")
    return f"Response from request {request_id}"

# Run 10 requests concurrently
async def run_requests():
    tasks = [
        fake_request(i)
        for i in range(1, 11)
    ]
    results = await asyncio.gather(*tasks)
    return results

# Demonstrate timeout
async def timeout_demo():
    try:
        result = await asyncio.wait_for(
            fake_request("SLOW", delay=5),
            timeout=2
        )
        print(result)
    except TimeoutError:
        print("Request timed out!")


# Main function
async def main():
    print("\n--- ASYNC REQUESTS ---")
    start = time.perf_counter()
    results = await run_requests()
    end = time.perf_counter()
    print("\n--- RESULTS ---")
    for result in results:
        print(result)
    print(f"\nExecution time: {end - start:.2f} seconds")
    print("\n--- TIMEOUT DEMO ---")
    await timeout_demo()
if __name__ == "__main__":

    asyncio.run(main())

# Output:
# --- ASYNC REQUESTS ---
# Request 1 started
# Request 2 started
# Request 3 started
# Request 4 started
# Request 5 started
# Request 6 started
# Request 7 started
# Request 8 started
# Request 9 started
# Request 10 started
# Request 1 completed
# Request 2 completed
# Request 3 completed
# Request 4 completed
# Request 5 completed
# Request 6 completed
# Request 7 completed
# Request 8 completed
# Request 9 completed
# Request 10 completed

# --- RESULTS ---
# Response from request 1
# Response from request 2
# Response from request 3
# Response from request 4
# Response from request 5
# Response from request 6
# Response from request 7
# Response from request 8
# Response from request 9
# Response from request 10

# Execution time: 2.00 seconds

# --- TIMEOUT DEMO ---
# Request SLOW started
# Request timed out!