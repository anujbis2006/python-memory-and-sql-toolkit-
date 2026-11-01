
import threading
import time


NUMBER = 2_000_000


def cpu_task(start, end):
    total = 0

    for i in range(start, end):
        total += i * i

    return total


def run_sequential():
    start = time.perf_counter()

    cpu_task(0, NUMBER)

    return time.perf_counter() - start


def run_multithreaded():
    start = time.perf_counter()

    threads = []
    chunk = NUMBER // 4

    for i in range(4):
        thread_start = i * chunk
        thread_end = (i + 1) * chunk

        thread = threading.Thread(
            target=cpu_task,
            args=(thread_start, thread_end)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return time.perf_counter() - start


if __name__ == "__main__":

    sequential = run_sequential()
    multithreaded = run_multithreaded()

    print("\n--- CPU BENCHMARK ---")
    print(f"Single thread: {sequential:.4f} seconds")
    print(f"Four threads: {multithreaded:.4f} seconds")
    print(f"Speedup: {sequential / multithreaded:.2f}x")
