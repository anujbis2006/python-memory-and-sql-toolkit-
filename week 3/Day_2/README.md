# Week 3 · Day 2 — Python Multiprocessing

Learn how Python starts processes, assigns work to them, shares data between
them, and measures whether parallel execution is worthwhile.

> **In one sentence:** A process pool gives a limited number of worker
> processes many tasks to perform; adding workers does not create CPU cores or
> make the CPU idle.

## What you'll learn

- What a process is, and how it differs from a thread.
- How to start and wait for a child process.
- How a pool distributes tasks among reusable workers.
- When to use `map()` or `submit()` and what a `Future` represents.
- Why processes need IPC to exchange data.
- How the GIL, process startup cost, and worker count affect performance.
- How to benchmark sequential, threaded, and process-based work fairly.

## Contents

- [Start here](#start-here)
- [Day 2 files](#day-2-files)
- [The basic model](#the-basic-model)
- [Tasks, workers, and CPU cores](#tasks-workers-and-cpu-cores)
- [Choosing a tool](#choosing-a-tool)
- [Important concepts](#important-concepts)
- [Run the examples](#run-the-examples)
- [Try it yourself](#try-it-yourself)
- [Quick reference](#quick-reference)
- [Key takeaways](#key-takeaways)

## Start here

Recommended reading order:

1. [`bench_process.py`](./bench_process.py) — start one process and observe
   its lifecycle.
2. [`process_pool.py`](./process_pool.py) — distribute work across a pool;
   compare `map()` and `submit()`.
3. [`GIL.py`](./GIL.py) — introduce CPU-bound work and the GIL.
4. [`Cost of Starting Processes.py`](./Cost%20of%20Starting%20Processes.py) —
   understand the overhead that can outweigh the work.
5. [`Passing Data Between Processes.py`](./Passing%20Data%20Between%20Processes.py)
   — send values using a queue or pipe.
6. [`Benchmarking.py`](./Benchmarking.py) — compare sequential, threaded, and
   process-pool execution.

## Day 2 files

| File | What it demonstrates | Main ideas |
|---|---|---|
| [`bench_process.py`](./bench_process.py) | Starts one child process, waits for it, and checks whether it is running. | `Process`, `start()`, `join()`, `is_alive()` |
| [`process_pool.py`](./process_pool.py) | Runs square calculations using two pool APIs. | `Pool`, `ProcessPoolExecutor`, `map()`, `submit()`, `Future` |
| [`GIL.py`](./GIL.py) | Defines a CPU-heavy calculation for discussing Python threads and processes. | CPU-bound work, GIL |
| [`Cost of Starting Processes.py`](./Cost%20of%20Starting%20Processes.py) | Explains why creating processes and switching between them has a cost. | Startup overhead, context switching, worker limits |
| [`Passing Data Between Processes.py`](./Passing%20Data%20Between%20Processes.py) | Sends a result through a queue and a message through a pipe. | IPC, `Queue`, `Pipe`, serialization |
| [`Benchmarking.py`](./Benchmarking.py) | Times the same CPU-bound calculation sequentially, with threads, and with processes. | `perf_counter()`, executors, benchmark interpretation |

## The basic model

A **task** is a piece of work, such as calculating `square(7)`. A **worker
process** is a separate Python process that can execute tasks. A **pool** keeps
workers available and hands them tasks to perform.

```mermaid
flowchart LR
    M[Main process] -->|submits tasks| Q[Work queue]
    Q --> W1[Worker process 1]
    Q --> W2[Worker process 2]
    W1 -->|result| M
    W2 -->|result| M
```

In the pool example, there are four input values but only two workers:

```text
Tasks:   square(1)  square(2)  square(3)  square(4)
Workers:     Worker 1             Worker 2
```

The pool reuses its workers for the queued tasks. With two workers, **at most
two tasks execute at the same time**; the rest wait until a worker is free.
The exact assignment and completion order can vary. `map()` returns results
in the same order as the input values.

## Tasks, workers, and CPU cores

These are different quantities:

| Term | Meaning | Example |
|---|---|---|
| Tasks | Units of work to complete | Four calls to `square()` |
| Workers | Processes available to do the work | `processes=2` |
| CPU cores | Hardware capacity for simultaneous CPU execution | A machine with 8 logical CPUs |

Changing the worker count changes how many tasks can run concurrently; it
does **not** change how many tasks exist or how many CPU cores your computer
has.

| Worker count | What to expect |
|---|---|
| `1` | One worker handles tasks one at a time; process startup still has a cost. |
| `2` | Up to two tasks can execute concurrently. |
| Around the available CPU count | A reasonable starting point for CPU-heavy work. |
| Far above the CPU count | Usually more competition, memory use, and scheduling overhead—not more CPU capacity. |

For four quick square operations, multiple processes may take longer than a
simple loop because starting workers and transferring tasks takes time. For
large CPU-heavy tasks, a few workers can make effective use of multiple CPU
cores. Measure your own workload rather than assuming more workers is better.

> **Correction to a common misunderstanding:** Multiprocessing does not make
> CPU load “free” or reduce the work. It distributes eligible work across
> processes and can increase total CPU use while the work is running.

## Choosing a tool

| Workload | Usually try first | Why |
|---|---|---|
| Small amount of work | Normal sequential code | Avoids concurrency and process-startup overhead. |
| CPU-heavy Python calculations | `ProcessPoolExecutor` | Separate processes can use multiple CPU cores. |
| Waiting for files, network, or other I/O | Threads or an async API | Work can make progress while another operation waits. |
| Many similar independent inputs | `map()` | Applies one function to many inputs and collects results in input order. |
| Different individual jobs or per-job handling | `submit()` | Returns a `Future` for each submitted call. |

These are starting points, not guarantees. Native libraries, Python
implementations, free-threaded builds, task size, and the machine can affect
the result. Benchmark realistic work on the environment where it will run.

## Important concepts

<details>
<summary><strong>1. Starting and waiting for a process</strong></summary>

`bench_process.py` uses `multiprocessing.Process`:

1. `Process(target=worker)` describes the function the child process should run.
2. `start()` launches the child.
3. The parent can continue while the child runs.
4. `join()` waits for the child to finish.
5. `is_alive()` reports whether the child is still running at that moment.

The `time.sleep(3)` in the second example makes the overlap easier to observe.
Without that delay, the child might finish before the parent checks
`is_alive()`.

</details>

<details>
<summary><strong>2. Pools, map, submit, and Future</strong></summary>

`process_pool.py` shows both `multiprocessing.Pool` and
`concurrent.futures.ProcessPoolExecutor`.

- `map(function, values)` schedules the function for each input and yields
  results in input order.
- `submit(function, value)` schedules one call and returns a `Future`.
- A `Future` is a handle for a result that may not be ready yet.
- `future.result()` waits for completion and returns the result; it also
  raises an exception if the submitted task failed.

Use the executor as a context manager (`with ...`) so it shuts down its
workers when the block ends. Functions submitted to a process pool should be
defined at module level so they can be imported by worker processes.

</details>

<details>
<summary><strong>3. The GIL and CPU-bound work</strong></summary>

In conventional GIL-enabled CPython, the Global Interpreter Lock (GIL)
generally allows only one thread at a time to execute Python bytecode within
one interpreter. As a result, adding threads does not generally make
pure-Python CPU calculations run in parallel across cores.

Separate processes have separate Python interpreters and separate GILs, so
they can run CPU-bound Python work on multiple cores. This comes with
additional startup, memory, and data-transfer costs. Python also has
free-threaded builds; behavior depends on the interpreter build and workload.

The `GIL.py` file defines a calculation but does not run a benchmark by
itself. The comparison is in `Benchmarking.py`.

</details>

<details>
<summary><strong>4. Startup cost and context switching</strong></summary>

Processes need operating-system resources. Creating workers, initializing
Python, sending inputs, collecting outputs, and cleaning up all take time.
The operating system also schedules runnable processes; switching between
them has overhead.

That overhead is worthwhile only when the work is large enough to benefit
from parallel execution. Creating hundreds of processes on a machine with a
small number of CPU cores does not create hundreds of cores.

</details>

<details>
<summary><strong>5. Inter-process communication (IPC)</strong></summary>

Each process has its own memory. A normal Python variable in the parent is
not automatically a shared variable in a child.

`Passing Data Between Processes.py` demonstrates:

- **Queue:** `put()` sends values and `get()` receives them; useful for
  passing messages through a queue.
- **Pipe:** `send()` and `recv()` communicate through connection endpoints;
  useful for a direct connection between processes.

Objects sent through these mechanisms are generally serialized (pickled).
Large or frequent transfers can be expensive. In the queue example, `get()`
waits until a result is available.

</details>

<details>
<summary><strong>6. Reading the benchmark carefully</strong></summary>

`Benchmarking.py` applies the same `calculate()` function to four inputs
sequentially, using a thread pool, and using a process pool. It measures
elapsed time with `time.perf_counter()`.

The numbers in comments are one run's sample output, **not expected
performance guarantees**. Results depend on CPU, Python build, operating
system, background load, and process startup method. A surprising result
doesn't prove that one concurrency model is universally faster.

For a fair comparison:

- Run each version more than once.
- Keep the calculation and input sizes the same.
- Avoid comparing results from different machines or loads as if they were
  controlled.
- Include pool startup in the timing if your real program will create a new
  pool for each run.
- Use work large enough that timer noise does not dominate.

</details>

## Run the examples

From the repository root, run each script with Python 3:

```bash
python3 "week 3/Day_2/bench_process.py"
python3 "week 3/Day_2/process_pool.py"
python3 "week 3/Day_2/GIL.py"
python3 "week 3/Day_2/Cost of Starting Processes.py"
python3 "week 3/Day_2/Passing Data Between Processes.py"
python3 "week 3/Day_2/Benchmarking.py"
```

`GIL.py` and `Cost of Starting Processes.py` are explanatory examples and
may not print output. `Benchmarking.py` performs several CPU-heavy loops and
can take a little while.

### Why the `if __name__ == "__main__":` guard matters

The process examples put process-starting code inside:

```python
if __name__ == "__main__":
    ...
```

Some platforms, including macOS and Windows, start worker processes by
importing the main module again. The guard prevents that import from starting
another copy of the program recursively. Keep process creation and pool
execution under this guard in scripts.

## Try it yourself

1. In `process_pool.py`, change `processes=2` or `max_workers=2` and verify
   that the result list remains `[1, 4, 9, 16]`.
2. Add more inputs. Notice that more tasks do not automatically mean more
   workers.
3. Compare a short task with a much larger CPU-bound task in
   `Benchmarking.py`. How does process startup affect the short task?
4. In `bench_process.py`, remove `time.sleep(3)`. Is the process always alive
   when checked? Why can the timing vary?
5. Try sending a small value through the queue and pipe examples. What would
   change if the value were a very large object?

<details>
<summary><strong>Quick self-check</strong></summary>

- Does `processes=2` mean exactly two tasks exist? **No**—it means up to two
  pool workers are available.
- Does adding workers create CPU cores or guarantee a speedup? **No.**
- Does `map()` return results in the order tasks finish? **No**—it returns
  them in input order.
- What does `join()` do? **Waits for the child process to finish.**
- Why use a queue or pipe? **Processes have separate memory and need a way to
  exchange data.**
- What is a `Future`? **A handle for a submitted computation and its eventual
  result or exception.**

</details>

## Quick reference

| API | Use |
|---|---|
| `Process(target=fn, args=...)` | Describe a child process to run. |
| `process.start()` | Start the child process. |
| `process.join()` | Wait for that process to finish. |
| `process.is_alive()` | Check whether it is still running. |
| `Pool(processes=n).map(fn, items)` | Apply one function to many values using a pool. |
| `ProcessPoolExecutor(max_workers=n)` | Create a process-based executor with up to `n` workers. |
| `executor.map(fn, items)` | Submit repeated calls and collect ordered results. |
| `executor.submit(fn, value)` | Submit one call and return a `Future`. |
| `future.result()` | Wait for and retrieve the result, or raise its task exception. |
| `multiprocessing.Queue()` | Pass messages between processes using a queue. |
| `multiprocessing.Pipe()` | Pass messages between connected process endpoints. |

## Key takeaways

1. **Tasks are work; processes are workers.** One worker can execute many
   queued tasks.
2. **More workers do not mean more cores.** Too many can slow a program down.
3. **Processes can help CPU-heavy Python work**, but they have startup and
   communication costs.
4. **Threads are often useful for I/O waits**; processes are often useful for
   CPU parallelism in conventional CPython.
5. **Processes have separate memory.** Use IPC when they need to exchange
   data.
6. **Measure your real workload.** Timing and speedup depend on the machine,
   Python build, and task size.
