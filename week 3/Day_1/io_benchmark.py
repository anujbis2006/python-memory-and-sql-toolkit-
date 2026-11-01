
import threading
import time


def download_file(file_id):
    print(f"Downloading file {file_id}")

    # Simulating network waiting time
    time.sleep(2)

    print(f"File {file_id} downloaded")


def run_sequential():
    start = time.perf_counter()

    for i in range(10):
        download_file(i)

    end = time.perf_counter()
    return end - start


def run_multithreaded():
    start = time.perf_counter()

    threads = []

    for i in range(10):
        thread = threading.Thread(
            target=download_file,
            args=(i,)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end = time.perf_counter()
    return end - start


if __name__ == "__main__":

    sequential_time = run_sequential()
    threaded_time = run_multithreaded()

    print("\n--- RESULTS ---")
    print(f"Sequential: {sequential_time:.2f} seconds")
    print(f"Multithreaded: {threaded_time:.2f} seconds")
    print(f"Speedup: {sequential_time / threaded_time:.2f}x")
