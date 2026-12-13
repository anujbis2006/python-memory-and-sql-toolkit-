# # Asyncio.gather + exception handling - 
# asyncio.gather() multiple awaitables ko concurrently schedule karke unke 
# results collect karta hai.

# Restaurant analogy:

# Tu waiter hai aur teen customers ke orders kitchen mein bhej diye. 
# Ab tu ek-ek order complete hone ka wait nahi kar raha. Jab sab ready honge, 
# tujhe results mil jayenge.
# gather() ke andar result order
# Ek interesting cheez:

# Agar get_user() pehle complete ho jaye aur get_products() baad mein, 
# tab bhi gather results ko original argument order mein return karega.

# Matlab result ordering predictable hai.

# Problem 
# Product api suceesfull
# User api Successfull
# Offer api failed

import asyncio
async def get_products():
    print("Fetching products...")
    await asyncio.sleep(2)
    return ["Laptop", "Phone", "Keyboard"]


async def get_user():
    print("Fetching user...")
    await asyncio.sleep(2)
    return "Anuj"


async def get_offers():
    print("Fetching offers...")
    await asyncio.sleep(2)
    raise RuntimeError("Offers API failed")

async def main():

    results = await asyncio.gather(
        get_products(),
        get_user(),
        get_offers(),
        return_exceptions=True
    )

    for result in results:

        if isinstance(result, Exception):
            print("Error:", result)

        else:
            print("Success:", result)


asyncio.run(main())
# Output:
# Success: ['Laptop', 'Phone', 'Keyboard']
# Success: Anuj
# Error: Offers API failed

# In this situation, the exception will propagate to the caller. But keep in mind:
# by default, gather() does not automatically cancel the other submitted tasks. 
# They can continue to run.

# Yahan humein ek useful feature milta hai.
# 4. return_exceptions=True

# Imagine tu homepage bana raha hai.
# Products API fail ho gayi, lekin user details aur offers available hain.
# Kya poori homepage fail kar deni chahiye?
# Nahi!
# Tu successful results display kar sakta hai aur failed section ko fallback de 
# sakta hai.

import asyncio

async def download_file():
    print("Download started")
    await asyncio.sleep(10)
    print("Download completed")


async def main():
    task = asyncio.create_task(download_file())
    await asyncio.sleep(2)
    task.cancel()
    print("Cancellation requested")
    try:
        await task
    except asyncio.CancelledError:
        print("Download task cancellation observed")
asyncio.run(main())