
import threading
import time


counter = 0
lock = threading.Lock()

THREADS = 10
INCREMENTS = 1000


def unsafe_increment():

    global counter

    for _ in range(INCREMENTS):

        current = counter

        # Simulate thread interruption
        time.sleep(0)

        counter = current + 1


def safe_increment():

    global counter

    for _ in range(INCREMENTS):

        with lock:
            counter += 1


def run_experiment(function):

    global counter
    counter = 0

    threads = []

    for _ in range(THREADS):
        thread = threading.Thread(target=function)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return counter


if __name__ == "__main__":

    expected = THREADS * INCREMENTS

    unsafe_result = run_experiment(unsafe_increment)

    safe_result = run_experiment(safe_increment)

    print("Expected value:", expected)
    print("Without Lock:", unsafe_result)
    print("With Lock:", safe_result)
