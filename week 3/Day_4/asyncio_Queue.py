# - Customers orders place karte hain.
# - Orders ek queue mein store hote hain.
# - Kitchen staff ek-ek order uthata hai.
# - Order prepare karta hai.
# - Phir next order uthata hai.
# Yahi Queue ka concept hai.
# Queue = Tasks ya data ko temporarily store karne ki jagah, jahan se workers items consume karte hain.
# Normally Queue FIFO hoti hai:

# FIFO = First In, First Out.

# Matlab jo pehle aaya, woh pehle process hoga.

# Ab har line samajh.
# Code	Meaning
# asyncio.Queue()->	New async queue
# await queue.put(x)->	Queue mein item add karo
# await queue.get()->	Queue se next item nikalo
# queue.empty()->	Check karo queue empty hai ya nahi
# queue.qsize()	-> Queue mein items ki count

# Important: get() tab tak wait kar sakta hai jab tak queue mein item available na ho. Aur bounded queue full hone par put() wait karega.
# 8. Queue ki real backend application
# Maan le tu apni e-commerce website launch karta hai.

# Ek user order place karta hai.

# Ab order ke baad ye saare kaam karne hain:
# 1. Order database mein save karna.
# 2. Confirmation email bhejna.
# 3. Invoice generate karna.
# 4. Inventory update karna.
# 5. Notification bhejna.
# Kya user ko in sabka wait karwana chahiye?

# Har baar nahi.

# Tu kuch background operations ko queue mein daal sakta hai.

# Producer and Consumer pattern
# Ab Queue ka asli power samajh.

# Do important terms:

# Producer: Jo queue mein data/tasks add karta hai.

# Consumer: Jo queue se data nikal kar process karta hai.

# Restaurant example:
# - Waiter = Producer.
# - Kitchen staff = Consumer.
# - Order counter = Queue.

import asyncio

# Creating Queue
async def producer(queue):
    for order_id in range(1, 6):

        order = f"Order-{order_id}"

        await queue.put(order)

        print("Produced:", order)

        await asyncio.sleep(0.5)

# Step 2 producer likho 
async def consumer(queue):
    while True:
        order = await queue.get()
        try:
            print("Processing:", order)
            await asyncio.sleep(2)
            print("Completed:", order)
        finally:
            queue.task_done()
# Iska kaam:
# - 5 orders generate karna.
# - Har order queue mein daalna.
# - Half-second ka gap rakhna.

# Step 3: Consumer likho
async def main():
    queue = asyncio.Queue()
    producer_task = asyncio.create_task(
        producer(queue)
    )
    consumer_tasks = [
        asyncio.create_task(consumer(queue))
        for _ in range(2)
    ]
    await producer_task
    await queue.join()
    for task in consumer_tasks:
        task.cancel()
    await asyncio.gather(
        *consumer_tasks,
        return_exceptions=True
    )

asyncio.run(main())

# Ab important lines:
# - while True: Consumer continuously kaam karega.
# - queue.get(): Next available order lega.
# - queue.task_done(): Batayega ki ye item processing complete ho gayi.
# queue.task_done() bahut important hai.

# Queue ko pata chalna chahiye ki kitne items abhi processing mein hain aur kitne complete ho gaye.

# Now merge and run all this !!
import asyncio

async def fetch_product(product_id, semaphore):
    async with semaphore:
        print(f"Fetching product {product_id}")
        await asyncio.sleep(2)
        print(f"Completed product {product_id}")


async def main():
    semaphore = asyncio.Semaphore(3)
    tasks = [
        fetch_product(i, semaphore)
        for i in range(10)
    ]
    await asyncio.gather(*tasks)

asyncio.run(main())

# Produced: Order-1
# Processing: Order-1
# Produced: Order-2
# Processing: Order-2
# Produced: Order-3
# Produced: Order-4
# Completed: Order-1
# Processing: Order-3
# Produced: Order-5
# Completed: Order-2
# Processing: Order-4
# Completed: Order-3
# Processing: Order-5
# Completed: Order-4
# Completed: Order-5
# Fetching product 0
# Fetching product 1
# Fetching product 2
# Completed product 0
# Completed product 1
# Completed product 2
# Fetching product 3
# Fetching product 4
# Fetching product 5
# Completed product 3
# Completed product 4
# Completed product 5
# Fetching product 6
# Fetching product 7
# Fetching product 8
# Completed product 6
# Completed product 7
# Completed product 8
# Fetching product 9
# Completed product 9