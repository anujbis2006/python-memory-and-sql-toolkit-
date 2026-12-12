# time.sleep()
# ye normal synchoronous sleep hai 
import time 
time.sleep(2) # program ko 2 second ke liye sleep kar deta hai
# means current block 2 second block rahega 

import asyncio

async def main():
    await asyncio.sleep(2) # ye asynchronous sleep hai

asyncio.run(main())

# means current coroutine 2 second ke liye suspend hogi 
# aur event loop dudre ready tasks ko execute kar skata ha 

import  asyncio
async def task():
    print('Task Started')
    await asyncio.sleep(2) # Simulating an I/O operation
    print('sleep for 2 seconds')
    print('Task Completed')

async def task2():
    print('Task2 Started')
    await asyncio.sleep(1) # Simulating an I/O operation
    print('sleep for 1 seconds')
    print('Task2 Completed')

async def main():
    await asyncio.gather(task(), task2()) # ye dono task ko simultaneously execute karega

asyncio.run(main())
# Task Started
# Task2 Started
# sleep for 1 seconds
# Task2 Completed
# sleep for 2 seconds
# Task Completed

# Golden rule - 
# Asyncio code mein blocking operation ko avoid karna chahiye.
# Agar kisi synnchronous blocking operation ko call karte ho toh event 
# loop ko block kar doge aur dusre tasks execute nahi honge.