# asyncio.run() - ye function event loop ko start karne ke liye use hota hai.
# 1. Event loop create karta hai.
# 2. main coroutine ko run karta hai.
# 3. Event loop ko close kar deta hai.
# 4. coroutine complete hone ka wait karta hai aur result return karta hai.


import asyncio
async def main():
    print('Program started')
    await asyncio.sleep(2)  # Simulating an I/O operation
    print('Program completed')

asyncio.run(main())

# Output:
# Program started
# (wait for 2 seconds)
# Program completed

# compare with normal function call:
def main():
    print('hello')

main() # Output: hello

# with Async pyhton:

import asyncio
async def main():
    print('hello')  

asyncio.run(main()) # Output: hello

# difference ye ha ki async function call karne par woh turant execute nahi hota, 
# instead woh ek coroutine object return karta ha jo future mein execute hoga.
