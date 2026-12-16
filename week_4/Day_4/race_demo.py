
import threading
import time

counter = 0
lock = threading.Lock()


# Without Lock
def unsafe_increment():
    global counter

    for _ in range(1000):
        old_value = counter
        time.sleep(0)
        counter = old_value + 1


# With Lock
def safe_increment():
    global counter

    for _ in range(1000):
        with lock:
            counter += 1


# Race condition demonstration
threads = []

for _ in range(4):
    t = threading.Thread(target=unsafe_increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Without Lock:", counter)


# Reset counter
counter = 0
threads = []

for _ in range(4):
    t = threading.Thread(target=safe_increment)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("With Lock:", counter)
# OUTPUT:
# Without Lock: 1030
# With Lock: 4000