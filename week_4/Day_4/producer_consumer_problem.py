# Ye OS synchronization ka classic problem hai.

# Producer: Data generate karta hai aur buffer mein add karta hai.

# Consumer: Buffer se data remove karke use karta hai.

# Suppose buffer ki maximum capacity 3 hai.
# Producer

# Items create karta hai

# Add item

# Shared Buffer (Capacity = 3)
# Item 1


# Item 2


# Item 3



# Buffer full ho toh Producer wait karega.
# Remove item

# Consumer

# Items use karta hai


# Rules:
# 1. Buffer full hai toh Producer wait karega.
# 2. Buffer empty hai toh Consumer wait karega.
# 3. Producer item add karega toh consumer ko notify karega.
# 4. Consumer item remove karega toh producer ko notify karega.



import threading
from collections import deque
import time

buffer = deque()
MAX_SIZE = 3

condition = threading.Condition()


def producer():

    for item in range(1, 6):

        with condition:

            while len(buffer) == MAX_SIZE:
                condition.wait()

            buffer.append(item)
            print("Produced:", item)

            condition.notify()

        time.sleep(0.5)


def consumer():

    for _ in range(5):

        with condition:

            while len(buffer) == 0:
                condition.wait()

            item = buffer.popleft()
            print("Consumed:", item)

            condition.notify()

        time.sleep(1)


p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)

p.start()
c.start()

p.join()
c.join()

print("All items processed")


# OUTPUT:
# Produced: 1
# Consumed: 1
# Produced: 2
# Consumed: 2
# Produced: 3
# Produced: 4
# Consumed: 3
# Produced: 5
# Consumed: 4
# Consumed: 5
# All items processed


# Output ka order scheduling ke hisaab se change ho sakta hai, lekin five items produce aur consume honge.

# Line-by-line important points:
# - deque() – buffer create karta hai.
# - MAX_SIZE = 3 – buffer ki maximum capacity.
# - threading.Condition() – coordination object.
# - with condition: – condition ka lock acquire karta hai.
# - while len(buffer) == MAX_SIZE: – buffer full hai toh producer wait karega.
# - condition.wait() – lock release karke wait karta hai.
# - buffer.append(item) – item add karta hai.
# - condition.notify() – waiting thread ko notify karta hai.
# - buffer.popleft() – oldest item remove karta hai.
# Notice karo: producer aur consumer dono same condition object use kar rahe hain. Isi se woh safely coordinate kar paate hain.
# Part 3: Mutex vs Semaphore vs Condition
# Ye comparison interview ke liye bahut important hai.
# Feature	Mutex	Semaphore	Condition
# Purpose	Exclusive access	Limited access	Thread coordination
# Access	One thread	Multiple threads, up to limit	Wait/notify
# Python	Lock()	Semaphore(n)	Condition()
# Example	Shared bank balance	3 lab computers	Producer-Consumer
# Ek simple trick yaad rakhna:
# - Mutex = Ek time par ek.
# - Semaphore = Ek time par limited number.
# - Condition = Wait karo jab tak condition true na ho.
