# Coroutine  - async def
# python mein jab tu kisi function ko "async def"  se define karta hai,
# toh woh asynchoronous function hota ha 

# Example:
# async def fetch_data():
#     print("Fetching data...")

# # This is different from normal fucntion
# def fetch_data():
#     print("Fetching data...")

# when normal function call hota hai, toh woh turant execute ho 
# jata hai aur result return kar deta hai.
# lekin async function call hota hai, toh woh turant execute nahi hota.
# Instead, woh ek coroutine object return karta hai jo future mein execute hoga.
# thats means function ka async execution abhi start nhi hua hai ..

import asyncio

# async def - > Coroutine function define karne ke liye use hota hai.
# fectch_data() - > Coroutine object return karega, jo future mein execute hoga.
# await fetch_data() - > Coroutine ko execute karne ke liye use hota hai.
# aur uska result wait krta hai 


async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)  # Simulating an I/O operation
    print("Data fetched!")

async def main():
    result = fetch_data()  # This returns a coroutine object
    print("Coroutine object:", result)
    await result  # Now we await the coroutine to execute it

asyncio.run(main())

# Ouptut :
# Coroutine object: <coroutine object fetch_data at 0x101295fc0>
# Fetching data...
# (wait for 2 seconds)
# Data fetched!


