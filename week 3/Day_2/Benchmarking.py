# now we comparaing 3 processes
# Measuring and comparing the performance of different implementations.

# 1. Normal sequential execution.
# 2. Multithreading.
# 3. Multiprocessing.

# normal CPU task - CPU intensive task
def calculate(n):
    total = 0
    for i in range(n):
        total += i
    return total

# same task executed by sequential execution

import time


if __name__ == "__main__":
    numbers = [10_000_000] * 4
    start = time.perf_counter()
    results = [calculate(n) for n in numbers]
    end = time.perf_counter()
    print("Sequential time:", end - start)
    print("Results:", results)

# OUTPUT: 
# Sequential time: 2.3762006250035483
# Results: [49999995000000, 49999995000000, 49999995000000, 49999995000000]

# Now multithereading
import threading

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

if __name__ == "__main__":
    numbers = [10_000_000] * 4
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(calculate, numbers))
    end = time.perf_counter()
    print("Thread time:", end - start)
    print("Results:", results)

# OUTPUT:
# Thread time: 1.7166553339993698
# Results: [49999995000000, 49999995000000, 49999995000000, 49999995000000]

# Now multiprocessing
import multiprocessing
if __name__ == "__main__":

    numbers = [10_000_000] * 4
    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(calculate, numbers))
    end = time.perf_counter()
    print("Process time:", end - start)
    print("Results:", results)

# OUTPUT:
# Process time: 0.7699732090040925
# Results: [49999995000000, 49999995000000, 49999995000000, 49999995000000]