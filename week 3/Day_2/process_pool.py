# Process Pool kya hota hai?
# Process Pool ka matlab hai:

# Pehle se kuch worker processes create kar lo aur unke beech tasks distribute kar do.

# multiprocessing_pool
import multiprocessing as mp
def square(n):
    return n*n

# processes=1: Tasks run in a single worker process, effectively no parallelism.
# processes=2: The four numbers are distributed across two worker processes.
# processes=4: The four numbers can run in four processes simultaneously.
# processes=None: Python creates roughly as many workers as available CPU cores.


if __name__ == "__main__":
    numbers = [1,2,3,4]
    with mp.Pool(processes=2) as pool:
        results = pool.map(square, numbers)
    print(results)  # Output: [1, 4, 9, 16]


# another methof to process the pool 
from concurrent.futures import ProcessPoolExecutor
def squares(n):
    return n*n

# processes=1: Tasks run in a single worker process, effectively no parallelism.
# processes=2: The four numbers are distributed across two worker processes.
# processes=4: The four numbers can run in four processes simultaneously.
# processes=None: Python creates roughly as many workers as available CPU cores.


if __name__ == "__main__":
    numbers = [1,2,3,4]
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(squares, numbers))
    print(results)  # Output: [1, 4, 9, 16]


# future() ans submit() method
# future() = A Future object represents a computation that may not have completed yet. It acts as a placeholder 
# for the result of an asynchronous operation. You can use the Future object to check if the computation is done, 
# wait for it to complete, and retrieve the result once it's available.

# submit() = The submit() method is used to submit a callable (function or method) 
# to an executor for execution.
from concurrent.futures import ProcessPoolExecutor

def square(n):
    return n * n

if __name__ == "__main__":

    with ProcessPoolExecutor(max_workers=4) as executor:

        future = executor.submit(square, 10)

        result = future.result()

        print(result)

# Importat Note:
# map() multiple inputs par same function chalane ke liye useful hai. 
# submit() individual tasks submit karne aur unke Future objects handle 
# karne ke liye useful hai.
