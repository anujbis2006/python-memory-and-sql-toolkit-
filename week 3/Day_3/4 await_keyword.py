# Await keyword
# ye Asyncio ka sabse important keyword hai 

# means - Is asynchronous operattions ke complete hone ka wait 
# karo ,aur jab tk ye wait kar rha ha , event loop doosre ready tasks
# execute kar sakta ha 

# Ex -  without Await or wih Await
import asyncio


async def fetch_def():
    asyncio.sleep(2)
    print("Data fetched!")
#  Here asyncio.sleep(2) ka coroutine await nahi kiya gaya .
# Isliye expected delay nahi hoga aur warining bhi aa sakta ha 

async def fetch_def_with_await():
    await asyncio.sleep(2)
    print("Data fetched!")
# abh function properly wait karega 

# improtant points to be remeneber 
# 1. await sirf async function ke andar hi use kiya ja sakta hai
# 2. Awaitable object ko awit kiya jata ha 
# 3. Await karne par current corutine suspend ho sakti hai 
# 4. Event loop doosre ready tasks ko execute taks ko execute kar sakta hai 
async def get_user():
    print("Getting user...")
    await asyncio.sleep(2)  # Simulating an I/O operation
    print("User fetched!")
    return 'Anuj'

async def main():
    user = await get_user()  # Awaiting the coroutine to execute it
    print("User:", user)

asyncio.run(main())

# Output - 
# Getting user...
# (wait 2 seconds)
# User fetched!
# User: Anuj

#  here return 'Anuj'ka result await get_user() ke thorugh user variable mein 
# stroe hua ha 


