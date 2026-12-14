# Race Condition kya hoti hai?
# Ab ek important advanced concept.

# Suppose multiple threads ek hi variable update kar rahe hain.
# counter = 0
import threading

counter = 0

lock = threading.Lock()


def increment():

    global counter

    for _ in range(100000):

        with lock:
            counter += 1


t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(counter)

# Thread A aur Thread B dono counter increment karte hain.

# Conceptually:
# 1. A counter ki value 0 read karta hai.
# 2. B bhi 0 read karta hai.
# 3. A calculates 1.
# 4. B calculates 1.
# 5. A writes 1.
# 6. B writes 1.
# Expected result 2 tha, actual result 1 ho sakta hai.

# Isko race condition kehte hain.

# Python mein shared mutable state ko protect karne ke liye Lock use kar sakte hain.
# Lock ka example
# import threadingcounter = 0lock = threading.Lock()def increment():    global counter    for _ in range(100000):        with lock:            counter += 1t1 = threading.Thread(target=increment)t2 = threading.Thread(target=increment)t1.start()t2.start()t1.join()t2.join()print(counter)


# Expected output:
# 200000


# with lock: ensure karta hai ki ek waqt par sirf ek thread protected section execute kare.

# Backend mein iska use:
# - Shared counters
# - In-memory shared data
# - Shared cache modifications
# - Resource coordination
# Note: Database transactions aur proper database concurrency control ko Python Lock replace nahi karta.
# 9. Threading ki limitations
# Har cheez ka solution threading nahi hai.
# Problem	Explanation
# Memory	Har thread ka overhead hota hai
# Context switching	Bahut threads performance hurt kar sakte hain
# Race conditions	Shared data unsafe ho sakta hai
# Deadlocks	Threads ek doosre ka wait kar sakte hain
# GIL	CPython mein CPU-bound Python threads par limitation
# Ek important distinction:
# - I/O-bound tasks: Threading useful ho sakti hai.
# - CPU-bound tasks: Multiprocessing often better choice hoti hai.
# - Many concurrent I/O connections: Asyncio bhi strong option hai.