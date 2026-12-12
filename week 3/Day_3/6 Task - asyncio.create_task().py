# ab tak humne ek coroutine ko await kakre execute kiya tha .
# lekin agr humne mulitple coroutines ko simultaneously execute karna ho toh hum 
# asyncio.create_task() ka use karte hai.
# which is known task 
#  task ek shedule coroutine hota hai jispe event loop execute kar sakte ha 

# task  = asyncio.create_task(fetch_data())  # This schedules the coroutine to be run as a task
# iska matlb :
# Coroutine ko schedule kar do .
# event loop ko ise excecute karna ka opportunity do 
# Task object return karo 

# Task create karne se corortine schedule ho jata hai ,
# Actual execution event loop ka scheduling par depend karta hai.

import asyncio

async def task():
    print('Task Started')
    await asyncio.sleep(2)  # Simulating an I/O operation
    print('Task Completed')

async def task2():
    print('Task2 Started')
    await asyncio.sleep(1)  # Simulating an I/O operation
    print('Task2 Completed')

async def main():
    # Creating tasks for both coroutines
    task1 = asyncio.create_task(task())
    task2_handle = asyncio.create_task(task2())

    # Awaiting both tasks to complete
    await task1
    await task2_handle
asyncio.run(main())

# Output:
# Task Started
# Task2 Started
# Task2 Completed
# Task Completed

