# ThreadPoolExecutor – Unlimited Threads ka alternative
# Day 6 mein humne ye use kiya tha:
# threading.Thread(    target=handle_client,    args=(conn, addr)).start()


# Ab is approach ko improve karte hain.

# Python mein concurrent.futures module hota hai.
# from concurrent.futures import ThreadPoolExecutor


# ThreadPool kya hota hai?

# Imagine ek restaurant mein 5 permanent waiters hain.

# 10 customers aaye:
# - First 5 ko waiters milenge.
# - Baaki 5 queue mein wait karenge.
# - Jaise hi waiter free hoga, next customer handle karega.
from concurrent.futures import ThreadPoolExecutor
import time


def task(number):
    print(f"Task {number} started")
    time.sleep(2)
    print(f"Task {number} completed")
with ThreadPoolExecutor(max_workers=3) as executor:
    for i in range(10):
        executor.submit(task, i)

# Samajh:
# - max_workers=3 = Maximum 3 worker threads.
# - submit() = Task ko pool mein submit karta hai.
# - Remaining tasks available worker ka wait karte hain.
# - with block finish hone par executor shutdown hota hai aur submitted tasks complete hone ka wait karta hai.
# Important: ThreadPool concurrency limit karta hai. Ye automatically har problem solve nahi karta. Long-running client connections ko bounded pool mein submit karoge toh saare workers occupied ho sakte hain aur new clients queue mein wait karenge.


# Graceful Connection Handling
# Day 6 mein humne connection close kiya tha:
# conn.close()


# Lekin agar beech mein exception aa jaye toh?

# Connection open reh sakta hai.

# Better approach:
def handle_client(conn, addr):
    try:
        print("Connected:", addr)
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print(data.decode())
            conn.sendall(b"Message received")
    except ConnectionError:
        print("Client disconnected unexpectedly")
    finally:
        conn.close()
        print("Connection closed")


# finally kyun use karte hain?
# finally block execute hota hai chahe try block successfully finish ho ya exception aaye.
# Isse cleanup reliable hota hai.
# Production code mein context managers aur resource cleanup patterns bhi use karte hain.
# Backend analogy: Database connection open kiya, query execute hui ya fail hui, dono cases mein connection release karna hai.