# Event loop Asynico ka central component hai. 
# Ye continuously check karta hai ki koi task ready 
# hai ya nahi execute hone ke liye. Agar koi task I/O operation 
# ke liye wait kar raha hai, toh event loop doosre tasks ko execute 
# karne ke liye switch kar deta hai.

# SImple langauge =. manager jo decide katra ha ki kaunsa asynchronous task kab excetute hoga.

# How its work !!
# Task A - API call
# Task B - Database query
# Task C - File read

# Task A ko API call karna hai. Jab tak API ka response nahi aata, 
# Task A wait karega. Event loop check karega ki Task B ready hai ya nahi. 
# Agar Task B ready hai, toh event loop Task B ko execute karega. Jab Task B 
# complete ho jayega, event loop firse check karega ki Task A ready hai ya nahi. 
# Agar API ka response aa gaya hai, toh event loop Task A ko resume karega.

import asyncio
async def task():
    print('Task Started')
    await asyncio.sleep(2) # Simulating an I/O operation
    print('Task Completed')

async def main():
    await task()

asyncio.run(main())

# # Output : -toolkit/week 3/Day_3/Event_loop.py'
# Task Started
# wait for 2 seconds
# Task Completed

