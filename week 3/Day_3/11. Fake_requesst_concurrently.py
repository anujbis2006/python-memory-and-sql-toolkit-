# Goal: 10 fake API requests simultaneously execute karni hain using asyncio.gather().

# Real API ki zarurat nahi. Hum asyncio.sleep() se network waiting simulate karenge.

import asyncio
async def fake_request(request_id):
    print(f"Request {request_id} started")
    await asyncio.sleep(2)
    print(f"Request {request_id} completed")
    return f"Response {request_id}"

async def main():
    tasks = [fake_request(i) for i in range(1, 11)]  # 10 fake requests
    results = await asyncio.gather(*tasks)
    print("All requests completed. Results:", results)

    for result in results:
        print(result)
    print("All requests completed.")

asyncio.run(main())

# Fetching data...
# The operation timed out!
# <l-toolkit/week 3/Day_3/10. asyncio.wait_for()_timeout Handling.py'
# Request API_1 started
# Request API_2 started
# Request API_3 started
# Request API_1 completed
# Request API_3 completed
# One or more requests timed out!
# <l-toolkit/week 3/Day_3/11. Fake_requesst_concurrently.py'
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
# All requests completed. Results: ['Response 1', 'Response 2', 'Response 3', 
# 'Response 4', 'Response 5', 'Response 6', 'Response 7', 'Response 8', 'Response 9',
#  'Response 10']
# Response 1
# Response 2
# Response 3
# Response 4
# Response 5
# Response 6
# Response 7
# Response 8
# Response 9
# Response 10
# All requests completed.

# 10 independent requests, each waiting for 2 seconds, approximately 2 seconds 
# mein complete ho sakti hain instead of 20 seconds sequentially.

# Yehi asynchronous concurrency ka practical advantage hai.