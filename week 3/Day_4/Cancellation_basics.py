# 5. Cancellation kya hota hai?
# Maan le user ne tere e-commerce website par product search kiya.
# Backend search operation start karta hai.
# Lekin user 1 second baad doosri search kar deta hai.
# Ab purani search ka result user ko chahiye hi nahi.
# Toh purani search ko cancel karna useful ho sakta hai.
# Isi concept ko task cancellation kehte hain.
# Restaurant analogy:
# Customer ne pizza order kiya. Kitchen ne banana start kiya.
# Lekin customer ne order cancel kar diya
# Ab kitchen ko batana hai ki is order par kaam rok do.

import asyncio


async def process_order():
    try:
        print("Order processing started")
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print("Order processing cancelled")
        raise
    finally:

        print("Cleaning resources...")

# Output:
# Order processing started
# Order processing cancelled
# Cleaning resources...

# Yahan task.cancel() cancellation request bhejta hai.

# Lekin ek baat samajh:
# Cancellation immediate forcefully kill karna nahi hota.
# Asyncio task ko cancellation signal deta hai. Usually next opportunity par coroutine mein CancelledError raise hota hai.

# raise kyun lagaya?
# Kyunki hum cancellation ko handle karke cleanup kar sakte hain, lekin cancellation ko chupana nahi chahiye.
# CancelledError ko generally dobara raise karna best practice hai.
# Step 3: finally ka use
# Production backend mein cleanup bahut important hai.
# Maan le:
# - Database connection open kiya.
# - File open ki.
# - Background operation start ki.
# Ab task cancel ho gaya.

# Toh resources release hone chahiye.

import asyncio

async def main():

    order_task = asyncio.create_task(process_order())
    await asyncio.sleep(1)
    order_task.cancel()
    print("Cancellation requested")

    try:
        await order_task
    except asyncio.CancelledError:
        pass

    queue = asyncio.Queue()

    await queue.put("Order 101")
    await queue.put("Order 102")
    await queue.put("Order 103")

    print(await queue.get())
    print(await queue.get())
    print(await queue.get())


asyncio.run(main())
# Output:
# Order 101
# Order 102
# Order 103

# finally cancellation ya normal completion, dono situations mein 
# cleanup ke liye execute hota hai.
# Real backend example:
# Maan le user payment processing page se disconnect kar gaya. 
# Tujhe request-scoped resources cleanup karne honge. Lekin ek important
#  production rule: user ka HTTP connection disconnect hone se payment transaction
#  ko blindly cancel mat karna. Payment state ko safely reconcile karna zaroori hai.