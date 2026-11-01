
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def process_task(task_id):
    print(f"Starting task {task_id}")

    time.sleep(2)

    return f"Task {task_id} completed"


if __name__ == "__main__":

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        futures = []

        for i in range(10):
            future = executor.submit(process_task, i)
            futures.append(future)

        for future in as_completed(futures):
            result = future.result()
            print(result)

    end = time.perf_counter()

    print(f"\nTotal execution time: {end - start:.2f} seconds")
