# why we need timeout for handling in asyncio.wait_for()?
# asyncio.wait_for() ka use karte waqt, agar koi coroutine ya task specified 
# time ke andar complete nahi hota hai, toh asyncio.wait_for() ek asyncio.TimeoutError 
# raise karta hai.

# for example 
# 1. Api ko 5 sec diye 
# 2. 5 sec mein response nahi aaya
# 3. Toh asyncio.TimeoutError raise hoga
# 4. backend appropriate action lega jaise ki retry, \
# log, ya user ko error message dikhana.

import asyncio


async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(10)  # Simulating a long-running I/O operation
    return "Data fetched"
async def main():
    try:
        # Wait for fetch_data() to complete with a timeout of 5 seconds
        result = await asyncio.wait_for(fetch_data(), timeout=5)
        print(result)
    except asyncio.TimeoutError:
        print("The operation timed out!")


# asyncio.run(main())

# Output:
# Fetching data...
# The operation timed out!

# fucntion ko 10 sec chaiye the lekin hamne max 5 sec diye 
# toh asyncio.TimeoutError raise hua aur except block execute hua

# technical detail - asyncio.wait_for() internally uses asyncio.create_task() to schedule the coroutine for execution.
# timeout hone par asyncio.wait_for() us task ko cancel kar deta hai,
# lekin agr operatio cancellation properly handle karta hai , toh 
# cancellation process bhi kuch additional time le sakta ha 


# timout with multiple request 

import asyncio
async def request (name,delay):
    print(f'Request {name} started')
    await asyncio.sleep(delay)  # Simulating an I/O operation
    print(f'Request {name} completed')
    return f'Result from request {name}'

async def main():

    tasks = [
        request('API_1', 2),
        request('API_2', 6),  # This will timeout
        request('API_3', 4),
    ]

    try:
        results = await asyncio.wait_for(asyncio.gather(*tasks), timeout=5)
        print("All requests completed. Results:", results)
    except asyncio.TimeoutError:
        print("One or more requests timed out!")

asyncio.run(main())

# Request API_1 started
# Request API_2 started
# Request API_3 started
# Request API_1 completed
# Request API_3 completed
# One or more requests timed out!

# Yahan *tasks ka matlab list ke elements ko individual arguments ki tarah pass 
# karna hai.

# API 1 aur API 2 jaldi complete ho sakti hain, lekin API 3 ke 5 seconds lagne 
# ke kaaran overall operation 3 seconds par timeout ho sakta hai.

# Ek caveat: Is tarah gather() par overall timeout lagane se timeout par pending
#  gathered operations bhi cancel ho sakte hain. Agar individual requests ko 
# independently timeout handle karna hai, toh har request ke around alag wait_for() 
# use karna better hoga.

