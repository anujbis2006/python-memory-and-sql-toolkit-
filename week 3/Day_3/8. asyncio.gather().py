# Gather -  
# Maan le tujhe time par 10 api request execute krne hain 
# har request ko 2 second lagte hain
# Agar tu sequentially execute karega toh 10*2 = 20 second lagenge
# Lekin agar tu asyncio.gather() ka use karega toh 10 requests simultaneously execute
# ho jaayenge aur sirf 2 second lagenge.

# So yha asyncio.gather() ka use karne ka main purpose ye hai ki multiple coroutines ko simultaneously execute karna.

import asyncio
async def taks (number):
    print(f'Task {number} started')
    await asyncio.sleep(2)  # Simulating an I/O operation
    print(f'Task {number} completed')
    return f'Result from task {number}'

async def main():
    results = await asyncio.gather(
        taks(1),
        taks(2),
        taks(3),
        taks(4),
        taks(5),
    )
    print("All tasks completed. Results:", results)

asyncio.run(main())

# Output:
# Task 4 started
# Task 5 started
# Task 1 completed
# Task 2 completed
# Task 3 completed
# Task 4 completed
# Task 5 completed
# All tasks completed. Results: ['Result from task 1', 'Result from task 2', 
# 'Result from task 3', 'Result from task 4', 'Result from task 5']

# Result input order mein return hote. hain ,
# completion prder mein nahi hote hain.

# Difference between asyncio.create_task() and asyncio.gather() -
# asyncio.create_task() - ye ek single coroutine ko schedule karne ke liye use hota hai.
# asyncio.gather() - ye multiple coroutines ko simultaneously schedule karne ke liye use hota hai aur unke results ko ek list mein return karta hai.
