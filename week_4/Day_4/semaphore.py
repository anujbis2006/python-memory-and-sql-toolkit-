# Code ka important explanation:
# - threading – Python mein multiple threads create karta hai.
# - counter – shared variable hai.
# - lock = threading.Lock() – ek lock create karta hai.
# - Thread() – new thread create karta hai.
# - start() – thread execute karna start karta hai.
# - join() – main program ko wait karwata hai jab tak thread finish na ho.
# - with lock: – lock acquire karta hai aur block complete hone par release bhi karta hai.
# time.sleep(0) unsafe example mein threads ko execution switch karne ka mauka deta hai. Isse race condition demonstrate karna easier hota hai. Actual output scheduling ke hisaab se vary kar sakta hai.

# Important interview point: Python ka GIL (Global Interpreter Lock) hone ka matlab ye nahi hai ki tumhare program mein race conditions kabhi nahi ho sakti. Shared data par compound operations ko protect karna phir bhi zaroori hai.
# 5. Semaphore
# Mutex aur Semaphore dono synchronization ke liye use hote hain, lekin dono ka purpose thoda different hai.

# Mutex: Ek time par ek thread ko access.

# Semaphore: Ek time par limited number of threads ko access.

# Example: Ek computer lab mein 3 computers available hain. 10 students hain. Ek time par maximum 3 students computers use kar sakte hain.

# Yahi Semaphore ka concept hai.


import threading
import time

semaphore = threading.Semaphore(3)

def use_computer(student):
    with semaphore:
        print(student, "is using a computer")
        time.sleep(2)
        print(student, "finished")

threads = []

for i in range(6):
    t = threading.Thread(
        target=use_computer,
        args=(f"Student {i+1}",)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# OUTPUT:
# Student 2 finished
# Student 1 finished
# Student 3 finished
# Student 4 is using a computer
# Student 5 is using a computer
# Student 6 is using a computer
# Student 6 finished
# Student 4 finished
# Student 5 finished


# Yahan:
# - Semaphore(3) ka matlab maximum 3 threads ek time par andar ja sakte hain.
# - Jab ek thread bahar aata hai, waiting thread ko chance milta hai.
# - with semaphore: automatically acquire/release karta hai.
# 6. Condition Variable
# Condition Variable ka use threads ko coordinate karne ke liye hota hai.

# Isme ek thread kisi condition ke true hone ka wait kar sakta hai, aur doosra thread condition change hone par notify kar sakta hai.

# Example:

# Ek consumer ko item chahiye, lekin buffer empty hai.
# - Consumer wait karega.
# - Producer item add karega.
# - Producer consumer ko notify karega.
# - Consumer item consume karega.
# Important methods:
# Method	Meaning
# wait()	Thread wait karta hai; associated lock release hota hai
# notify()	Ek waiting thread ko wake-up signal deta hai
# notify_all()	Saare waiting threads ko wake-up signal deta hai
# wait() ke baad thread ko condition dobara check karni chahiye. Isi liye hum if ke bajaye while use karte hain.
