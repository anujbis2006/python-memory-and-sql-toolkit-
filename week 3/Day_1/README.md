# Week 3, Day 1: Python Threads and Concurrency

This lesson introduces Python threads through small, runnable examples. The
files progress from creating threads, to measuring I/O and CPU work, to
protecting shared data, and finally to using a thread pool.

## Learning goals

After completing Day 1, you should be able to:

- explain the difference between a process, a thread, concurrency, and
  parallelism;
- create a thread with `threading.Thread`;
- start a thread and wait for it with `join()`;
- identify I/O-bound and CPU-bound work;
- explain why Python threads usually help I/O-bound work more than CPU-bound
  work;
- recognize a race condition;
- protect shared state with `threading.Lock`; and
- use `ThreadPoolExecutor` and `Future` objects for managed concurrency.

## Important idea: concurrency is not automatically parallelism

A thread is an execution path inside a process. Threads in the same process
share memory, which makes communication easy but also makes shared data
dangerous.

**Concurrency** means that multiple tasks make progress during the same
period. **Parallelism** means that tasks execute at the same instant on
different CPU cores. Python's standard CPython interpreter has a Global
Interpreter Lock (GIL), so Python bytecode from two ordinary threads generally
does not execute on two cores at the same instant. Threads can still be very
effective while one thread is waiting for network, disk, or another I/O
operation.

For CPU-heavy Python code, consider `multiprocessing` or another
parallel-computation approach. For I/O-heavy code, threads are often a simple
and useful choice.

## Recommended reading order

1. [`bench_threads.py`](./bench_threads.py) — basic thread lifecycle.
2. [`io_benchmark.py`](./io_benchmark.py) — why threads help waiting work.
3. [`cpu_benchmark.py`](./cpu_benchmark.py) — why threads do not usually speed
   up CPU-heavy Python code.
4. [`race_condition.py`](./race_condition.py) — the danger of shared state.
5. [`real_life_threads.py`](./real_life_threads.py) — a lock-based
   coordination experiment.
6. [`thread_pool.py`](./thread_pool.py) — a higher-level thread API.

## Running and checking the examples

Run a file from the repository root:

```bash
python "week 3/Day_1/bench_threads.py"
python "week 3/Day_1/io_benchmark.py"
python "week 3/Day_1/cpu_benchmark.py"
python "week 3/Day_1/race_condition.py"
python "week 3/Day_1/thread_pool.py"
```

The I/O example waits for about 2 seconds per sequential operation, and the
thread-pool example waits for about 6 seconds with four workers. Timings vary
with the computer and system load. The race-condition result is intentionally
not guaranteed to be the expected value.

Check syntax without running the programs:

```bash
python -m py_compile "week 3/Day_1/"*.py
```

## 1. `bench_threads.py`: creating and joining threads

### Code explained

| Code | Explanation |
| --- | --- |
| `import threading` | Imports Python's standard threading module. |
| `import time` | Provides sleeping and clock functions. |
| `class myThread(threading.Thread):` | Defines a custom thread class by inheriting from `Thread`. Class names are conventionally written as `MyThread`; the existing name is kept for learning continuity. |
| `__init__(self, threadID, name, counter)` | Receives configuration when a thread object is created. |
| `threading.Thread.__init__(self)` | Initializes the parent `Thread` object. |
| `self.threadID`, `self.name`, `self.counter` | Stores the values on this particular thread object. |
| `print_time(...)` | Defines the work performed by the thread. |
| `while counter:` | Repeats while the local counter is non-zero. |
| `time.sleep(delay)` | Pauses this thread, allowing another thread to run. |
| `time.ctime(time.time())` | Converts the current Unix timestamp into readable text. |
| `print(...)` | Displays which thread ran, the time, and the remaining count. |
| `counter -= 1` | Decreases only this method call's local counter. |
| `run(self)` | Defines the entry point executed by `start()`. |
| `thread1 = myThread(...)` | Creates a thread object; it does not start it yet. |
| `thread1.start()` | Starts a new thread and eventually calls its `run()` method. |
| `thread1.join()` | Makes the main thread wait until `thread1` finishes. |
| `print("Done...")` | Runs after both worker threads have completed. |

`start()` must be used instead of calling `run()` directly. Calling
`thread1.run()` would execute the method in the current thread and would not
create concurrent work. The output order is nondeterministic because the
operating system schedules the threads.

## 2. `io_benchmark.py`: threads for I/O-bound work

### Code explained

| Code | Explanation |
| --- | --- |
| `download_file(file_id)` | Models one file download. |
| `time.sleep(2)` | Simulates network waiting; it does not consume the CPU continuously. |
| `run_sequential()` | Downloads IDs 0 through 9 one after another. |
| `start = time.perf_counter()` | Starts a high-resolution elapsed-time measurement. |
| `for i in range(10)` | Produces ten file IDs. |
| `end = time.perf_counter()` | Captures the finish time. |
| `return end - start` | Returns the elapsed duration in seconds. |
| `run_multithreaded()` | Starts one thread for each simulated download. |
| `threads = []` | Keeps references so every thread can later be joined. |
| `thread = threading.Thread(target=..., args=(i,))` | Configures a thread to call `download_file(i)`. |
| `threads.append(thread)` | Stores the thread object. |
| `thread.start()` | Begins the download task. |
| `for thread in threads: thread.join()` | Waits for every download before measuring completion. |
| `sequential_time / threaded_time` | Calculates the measured speedup. |

Sequential execution waits roughly `10 * 2` seconds. The threaded version can
wait for the ten sleeps at approximately the same time, so it is usually close
to 2 seconds plus scheduling overhead. Real downloads need error handling,
timeouts, retry policy, and a bounded number of workers.

## 3. `cpu_benchmark.py`: threads and CPU-bound work

### Code explained

| Code | Explanation |
| --- | --- |
| `NUMBER = 2_000_000` | Sets the total amount of arithmetic work. |
| `cpu_task(start, end)` | Computes a sum of squares for one range. |
| `total = 0` | Initializes the accumulator. |
| `for i in range(start, end)` | Visits every integer in the assigned range. |
| `total += i * i` | Squares the value and adds it to the accumulator. |
| `run_sequential()` | Times one call covering the complete range. |
| `threads = []` | Holds the four worker objects. |
| `chunk = NUMBER // 4` | Divides the work into four equal integer chunks. |
| `thread_start` / `thread_end` | Calculates each worker's range. |
| `Thread(target=cpu_task, args=(...))` | Creates a worker that performs its range. |
| `thread.start()` | Schedules the worker. |
| `thread.join()` | Ensures all workers finish before timing ends. |
| `if __name__ == "__main__":` | Runs the benchmark only when this file is executed directly, not when imported. |
| `sequential / multithreaded` | Reports the ratio of the two measured durations. |

The workers return values, but `run_multithreaded()` does not collect those
values. That is acceptable here because the example measures scheduling cost,
but a real parallel calculation must collect and combine worker results.
Because the work is Python bytecode, thread scheduling and GIL contention can
make four threads no faster, or even slower, than one thread.

## 4. `race_condition.py`: shared state and locks

### Code explained

| Code | Explanation |
| --- | --- |
| `counter = 0` | Creates shared mutable state visible to all threads. |
| `lock = threading.Lock()` | Creates a mutual-exclusion lock. |
| `THREADS = 10` | Sets the number of workers. |
| `INCREMENTS = 1000` | Sets the increments performed by each worker. |
| `unsafe_increment()` | Changes the shared counter without protection. |
| `global counter` | Tells Python that assignments target the module variable. |
| `current = counter` | Reads the shared value. |
| `time.sleep(0)` | Gives another thread a chance to run between the read and write. |
| `counter = current + 1` | Writes a value based on a possibly stale read. |
| `safe_increment()` | Changes the counter while holding the lock. |
| `with lock:` | Acquires the lock, runs the block, and releases it even if an exception occurs. |
| `run_experiment(function)` | Runs either increment strategy from a clean counter. |
| `Thread(target=function)` | Gives each worker the selected increment function. |
| `expected = THREADS * INCREMENTS` | Calculates the correct result: 10,000. |
| `unsafe_result` / `safe_result` | Compares unprotected and protected updates. |

The unsafe operation is logically a read-modify-write sequence. Two threads
can read the same value, calculate the same next value, and overwrite one
another's result. The lock makes the entire sequence exclusive. The safe
result should be 10,000; the unsafe result may be smaller and can vary between
runs.

## 5. `real_life_threads.py`: lock coordination

This example gives three threads names that resemble application tasks:
payment, email sending, and page loading. `myThread` acquires `threadLock`
before printing, while `myThread2` releases and then reacquires the lock.
`acquire()` waits until the lock is available; `release()` makes it available
to another thread.

The constructor, `print_time()`, `run()`, `start()`, and `join()` lines have
the same roles as in `bench_threads.py`. The important new lines are:

| Code | Explanation |
| --- | --- |
| `threadLock = threading.Lock()` | Creates the shared coordination primitive. |
| `threadLock.acquire()` | Blocks until this thread obtains the lock. |
| `self.print_time(...)` | Holds the lock while the simulated task prints. |
| `threadLock.release()` | Unlocks after the task. |
| `threadLock.release()` in `myThread2` | Intentionally hands control to another thread in this experiment. |
| `threadLock.acquire()` in `myThread2` | Waits to regain the lock before doing its work. |

**Caution:** this is a demonstration of low-level lock operations, not a
recommended production coordination pattern. A bare `release()` can raise
`RuntimeError` if the lock is not currently locked, and the choreography is
sensitive to scheduling. Production code should normally use `with lock:` and
avoid releasing a lock from a thread that did not acquire it. Run this file
only as an experiment and inspect its behavior.

## 6. `thread_pool.py`: managed worker threads

### Code explained

| Code | Explanation |
| --- | --- |
| `ThreadPoolExecutor, as_completed` | Imports a pool manager and a completion iterator. |
| `process_task(task_id)` | Represents one independent task. |
| `return f"Task ... completed"` | Produces a result for the future. |
| `with ThreadPoolExecutor(max_workers=4) as executor:` | Creates at most four worker threads and shuts them down automatically. |
| `future = executor.submit(process_task, i)` | Queues a call and immediately returns a `Future`. |
| `futures.append(future)` | Keeps every future for result collection. |
| `for future in as_completed(futures)` | Yields futures in completion order, not submission order. |
| `result = future.result()` | Gets the return value or re-raises an exception from the worker. |
| `end - start` | Measures the complete pool lifetime, including shutdown. |

Ten two-second tasks with four workers complete in about three waves, or
roughly six seconds, rather than twenty seconds. A pool avoids repeatedly
creating threads and limits concurrency. Use `future.result()` so worker
exceptions are not silently ignored.

## Common rules and mistakes

1. Create a thread with `Thread(...)`, but use `start()` to run it.
2. Keep thread references and call `join()` before using their results.
3. Do not assume output order; scheduling is nondeterministic.
4. Protect every shared read-modify-write operation, not only the write.
5. Keep lock sections short so other threads are not unnecessarily blocked.
6. Prefer `with lock:` over manually paired `acquire()` and `release()`.
7. Prefer `ThreadPoolExecutor` when tasks have the same general shape.
8. Use processes for CPU-heavy Python work when genuine parallelism is needed.
9. Measure with `time.perf_counter()` and compare multiple runs, not one
   lucky timing.

## Practice tasks

1. Change `io_benchmark.py` to use a `ThreadPoolExecutor` with four workers.
2. Make `cpu_benchmark.py` return each partial sum and combine the results.
3. Add a `threading.Event` that asks workers to stop early.
4. Add exception handling around `future.result()` in `thread_pool.py`.
5. Replace the manual lock choreography in `real_life_threads.py` with
   `with threadLock:` and explain the difference.
