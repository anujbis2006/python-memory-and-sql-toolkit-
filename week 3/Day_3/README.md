# Week 3 · Day 3 — Learn Python `asyncio` from the Basics

Welcome! This lesson introduces asynchronous Python step by step, with small
examples before a practical backend-style example. You do not need a web
server, API key, or third-party package: these demos use Python's built-in
`asyncio` library and simulate waiting with `asyncio.sleep()`.

> **The main idea:** When an asynchronous task has to wait for I/O, it can
> pause at `await` and let the event loop run another ready task.

## What you'll learn

- The difference between normal functions and coroutines.
- What the event loop does.
- How `await`, `asyncio.run()`, and `asyncio.sleep()` fit together.
- How to schedule one or many tasks using `create_task()` and `gather()`.
- What `Future` means and how timeouts work.
- How these pieces can combine in a simple backend-style request.

## Contents

- [Start here](#start-here)
- [Asyncio in plain language](#asyncio-in-plain-language)
- [How the event loop works](#how-the-event-loop-works)
- [All Day 3 files](#all-day-3-files)
- [Run the lessons](#run-the-lessons)
- [Important rules and common mistakes](#important-rules-and-common-mistakes)
- [Practice and self-check](#practice-and-self-check)
- [Quick reference](#quick-reference)

## Start here

Follow the files in number order. Each file focuses on one idea:

1. Learn what `asyncio` is.
2. See the event loop.
3. Create and await a coroutine.
4. Understand what `await` does.
5. Start a program with `asyncio.run()`.
6. Schedule tasks using `asyncio.create_task()`.
7. Read about `Future` objects.
8. Run several coroutines with `asyncio.gather()`.
9. Compare blocking and asynchronous sleep.
10. Set a time limit with `asyncio.wait_for()`.
11. Simulate multiple requests.
12. Put the ideas together in a backend-style example.

## Asyncio in plain language

Imagine one person taking orders at a cafe. If they stand still while one
order is being prepared, they cannot take another order. If they hand the
order to the kitchen and serve another customer while it is being prepared,
they use the waiting time well.

An asynchronous program works similarly for **I/O waits**, such as waiting
for a network response or a database query. The event loop coordinates tasks;
when one task reaches an `await` that is not ready yet, the loop can run other
ready tasks.

| Word | Beginner-friendly meaning |
|---|---|
| Coroutine | An asynchronous function declared with `async def`, or the awaitable object returned when that function is called. |
| `await` | Pause this coroutine until an awaitable operation is ready; meanwhile the event loop can run other tasks. |
| Event loop | The coordinator that schedules and resumes asynchronous tasks. |
| Task | A coroutine scheduled to run on the event loop. |
| Future | An object representing a result that may become available later. An `asyncio.Task` is a kind of Future. |
| I/O-bound | Work that spends much of its time waiting for input/output, such as a network or database response. |
| Blocking | An operation that holds up the current thread, preventing the event loop from running other tasks on it. |

### What asyncio does—and does not do

| Situation | What to expect |
|---|---|
| Many tasks waiting on network or database I/O | They can make progress concurrently on one event loop, if the I/O library is asynchronous. |
| A task reaches `await asyncio.sleep(...)` | It pauses, giving the event loop a chance to run other tasks. |
| A task runs a long, ordinary CPU loop | It keeps the event loop busy until it finishes; other tasks cannot run on that loop during that time. |
| A task calls blocking code such as `time.sleep()` | It blocks the event-loop thread; other tasks on that loop cannot make progress until it returns. |
| CPU-heavy work needs multiple CPU cores | Consider a process pool or another CPU-parallel approach; `asyncio` alone does not make Python code run in parallel across cores. |

Asyncio is **concurrency**, not a guarantee of CPU parallelism. It is most
useful when tasks spend time waiting and can yield control with `await`.

## How the event loop works

```mermaid
flowchart TD
    A[Start the program] --> B[asyncio.run calls the main coroutine]
    B --> C[Event loop runs a task]
    C --> D{Task reaches await?}
    D -- No --> E[Task continues running]
    E --> D
    D -- Yes, result is ready --> F[Continue this task]
    D -- Yes, operation must wait --> G[Pause task and let the loop check other tasks]
    G --> H[Waiting operation becomes ready]
    H --> F
    F --> I[Coroutine completes]
    I --> J[asyncio.run closes the event loop]
```

For example, suppose three requests each spend two seconds waiting:

```mermaid
gantt
    title Waiting on I/O: sequential versus concurrent
    dateFormat X
    axisFormat %Ss
    section Sequential
    Request A :a1, 0, 2
    Request B :a2, after a1, 2
    Request C :a3, after a2, 2
    section Concurrent
    Request A :b1, 0, 2
    Request B :b2, 0, 2
    Request C :b3, 0, 2
```

This is a simplified illustration: real timing depends on the work, machine,
network, and library. The important point is that asynchronous I/O can overlap
waiting time; it does not make each individual request itself faster.

## All Day 3 files

| # | File | What it teaches | What to look for |
|---:|---|---|---|
| 1 | [`1 asyncio_basics.py`](./1%20asyncio_basics.py) | Runs ten simulated requests and demonstrates a timeout. | `gather()`, elapsed time, `wait_for()` |
| 2 | [`2 Event_loop.py`](./2%20Event_loop.py) | Runs one coroutine through the event loop. | `asyncio.run()`, `await` |
| 3 | [`3 Coroutine_async_def.py`](./3%20Coroutine_async_def.py) | Shows that calling an `async def` function creates a coroutine object. | Coroutine creation and awaiting |
| 4 | [`4 await_keyword.py`](./4%20await_keyword.py) | Compares a missing `await` with awaited work and returns a user value. | Awaiting, coroutine execution, return values |
| 5 | [`5 asyncio.run().py`](./5%20asyncio.run%28%29.py) | Shows how to start and finish a top-level async program. | `asyncio.run()` |
| 6 | [`6 Task - asyncio.create_task().py`](./6%20Task%20-%20asyncio.create_task%28%29.py) | Schedules two coroutines as tasks. | `create_task()`, task handles |
| 7 | [`7. Puture_Just the idea.py`](./7.%20Puture_Just%20the%20idea.py) | Explains Future and Task using notes. | Pending work, eventual result, Task/Future relationship |
| 8 | [`8. asyncio.gather().py`](./8.%20asyncio.gather%28%29.py) | Runs five coroutines together and collects their results. | `gather()`, result ordering |
| 9 | [`9. asyncio.sleep().py`](./9.%20asyncio.sleep%28%29.py) | Contrasts blocking `time.sleep()` with `await asyncio.sleep()`. | Blocking versus yielding |
| 10 | [`10. asyncio.wait_for()_timeout Handling.py`](./10.%20asyncio.wait_for%28%29_timeout%20Handling.py) | Places a time limit around multiple requests. | Timeout, cancellation, `gather()` |
| 11 | [`11. Fake_requesst_concurrently.py`](./11.%20Fake_requesst_concurrently.py) | Simulates ten concurrent API requests without internet access. | `gather()` and returned values |
| 12 | [`12. Backend_development_use.py`](./12.%20Backend_development_use.py) | Fetches fake product, inventory, and recommendation data together. | Combining async operations for a page response |

### File-by-file guide

<details>
<summary><strong>1. asyncio basics — ten requests and a timeout</strong></summary>

`fake_request()` waits asynchronously for two seconds. `run_requests()` gives
ten such coroutines to `asyncio.gather()`, so their waits overlap. The results
are then printed. The file also runs a slow request with a two-second timeout
even though that request is set to wait five seconds.

The two parts take about four seconds in total on a typical run: about two
seconds for the ten concurrent waits, then about two seconds before the
timeout. Timing can vary. The request here is simulated; it does not call a
real API.

</details>

<details>
<summary><strong>2. Event loop — the coordinator</strong></summary>

This file defines one coroutine, `task()`, and runs it with `asyncio.run()`.
It prints a start message, awaits a two-second sleep, and then prints a
completion message.

This shows the event loop running and resuming a coroutine. Since this example
has only one task, it does not demonstrate switching to a second task; compare
it with files 6, 8, and 9 for that.

</details>

<details>
<summary><strong>3. Coroutine — what `async def` creates</strong></summary>

Calling `fetch_data()` does not immediately run its body. It creates a
coroutine object, which the example prints. `await result` then runs that
coroutine and waits for it to finish.

In everyday code, you will usually write `await fetch_data()` directly, or
schedule it as a task when it should run alongside other work.

</details>

<details>
<summary><strong>4. `await` — wait without blocking the event loop</strong></summary>

This file defines `fetch_def()`, which calls `asyncio.sleep(2)` without
`await`, and `fetch_def_with_await()`, which uses `await` correctly. The
program's `main()` does not call either of these demonstration functions; it
calls `get_user()` instead.

If `fetch_def()` were called, its sleep would not actually be awaited: the
delay would not happen, and Python may warn that a coroutine was never
awaited. In contrast, `await asyncio.sleep(2)` suspends the current coroutine
for two seconds and lets the event loop run other ready tasks.

</details>

<details>
<summary><strong>5. `asyncio.run()` — the program entry point</strong></summary>

`asyncio.run(main())` creates an event loop, runs the top-level coroutine
until it finishes, and then closes the loop. The file compares a normal
function call with running an async `main()`.

Use `asyncio.run()` once at a script's entry point. Do not call it from inside
an already-running event loop, such as from an `async` web handler or some
notebook cells; in those contexts, `await` the coroutine instead.

</details>

<details>
<summary><strong>6. `asyncio.create_task()` — schedule work</strong></summary>

`asyncio.create_task()` schedules each coroutine to run as an `asyncio.Task`.
The example creates two tasks before awaiting them. This lets both sleep
operations progress concurrently: the one-second task is expected to finish
before the two-second task.

Creating the task schedules it; keeping the task handle lets your code later
await its completion or inspect its result.

</details>

<details>
<summary><strong>7. Future — an explanation-only file</strong></summary>

This file contains notes and no runnable demonstration, so running it prints
nothing. A Future represents an eventual result (or exception). An
`asyncio.Task` is a Future-like object that runs a coroutine. In normal
application code, use `create_task()` to schedule a coroutine; manually
creating low-level Futures is usually unnecessary.

</details>

<details>
<summary><strong>8. `asyncio.gather()` — collect multiple results</strong></summary>

The example gives five coroutines to `asyncio.gather()`. They each wait for
two seconds, and `gather()` returns their results in the same order as the
coroutines were passed in.

The order in which start or completion messages appear is a scheduling detail
and may vary. Do not confuse that print order with the order of the returned
result list.

</details>

<details>
<summary><strong>9. `asyncio.sleep()` — blocking versus yielding</strong></summary>

`time.sleep(2)` is a normal blocking call: it holds up the thread while it
sleeps. `await asyncio.sleep(2)` pauses only the current coroutine and gives
the event loop a chance to run other tasks.

The file's final example uses `asyncio.gather()` with two sleeping
coroutines, so the one-second task can finish while the two-second task is
waiting.

</details>

<details>
<summary><strong>10. `asyncio.wait_for()` — add a deadline</strong></summary>

The first timeout example is commented out. The active example runs three
simulated requests together under one overall five-second limit. Requests
that finish in two and four seconds complete; the six-second request is still
pending when the deadline is reached.

When the overall timeout expires, `wait_for()` cancels the operation it is
waiting on, which can cancel pending work in the gathered group. This is one
shared deadline, not a separate five-second allowance for each request.
Cancellation behavior depends on how the coroutine handles cancellation.

</details>

<details>
<summary><strong>11. Fake requests — a small concurrency demo</strong></summary>

This file starts ten fake requests with `gather()`. Each waits two seconds,
then returns a response string. Because the waits overlap, the group takes
about two seconds rather than ten times two seconds. The code prints the
result list and then each result.

It uses `asyncio.sleep()` and makes no network calls.

</details>

<details>
<summary><strong>12. Backend development — combine independent work</strong></summary>

This example simulates loading a product, checking inventory, and getting
recommendations. `asyncio.gather()` starts the three independent operations
together, and `product_page()` combines their results into one dictionary.

The simulated waits are two, one, and three seconds. The total is therefore
about three seconds, the longest wait, rather than six seconds sequentially.
In a real backend, the operations must use async-compatible database or
network clients for their waiting to yield control.

</details>

## Run the lessons

Use Python 3.7 or newer. The examples use only the Python standard library.
Run commands from the **repository root**; quote each path because the
directory and several filenames contain spaces or punctuation.

```bash
python3 "week 3/Day_3/1 asyncio_basics.py"
python3 "week 3/Day_3/2 Event_loop.py"
python3 "week 3/Day_3/3 Coroutine_async_def.py"
python3 "week 3/Day_3/4 await_keyword.py"
python3 "week 3/Day_3/5 asyncio.run().py"
python3 "week 3/Day_3/6 Task - asyncio.create_task().py"
python3 "week 3/Day_3/7. Puture_Just the idea.py"
python3 "week 3/Day_3/8. asyncio.gather().py"
python3 "week 3/Day_3/9. asyncio.sleep().py"
python3 "week 3/Day_3/10. asyncio.wait_for()_timeout Handling.py"
python3 "week 3/Day_3/11. Fake_requesst_concurrently.py"
python3 "week 3/Day_3/12. Backend_development_use.py"
```

Expected output includes start/completion messages and simulated response
values. Exact timing and the order of concurrent print messages may vary.
File 7 is notes only and prints nothing.

## Important rules and common mistakes

| Do | Avoid |
|---|---|
| Use `await` on async operations inside an `async def` function. | Calling an async function and forgetting to await or schedule its coroutine. |
| Use async-compatible I/O libraries in async code. | Calling blocking I/O or `time.sleep()` on the event-loop thread. |
| Use `asyncio.run(main())` at the top level of a regular script. | Starting another event loop with `asyncio.run()` when one is already running. |
| Use `gather()` for a group of coroutines and collect their results. | Assuming async code automatically makes CPU-heavy work faster. |
| Set a timeout that matches the whole operation or each request as needed. | Assuming one timeout around `gather()` is an independent timeout per task. |

## Practice and self-check

Try these after running the examples:

1. Change the sleep in file 11 from two seconds to one second. Does the group
   still take about the duration of one sleep?
2. Add an eleventh fake request to file 11. Does the result list include it?
3. In file 6, make the second task sleep for three seconds. Which task should
   finish first?
4. In file 10, change the overall timeout from five seconds to seven. Does
   the six-second request finish?
5. In file 12, change each fake operation's sleep. Which wait determines the
   approximate total time?

<details>
<summary><strong>Check your understanding</strong></summary>

- **Does `async def` run the function body immediately when called?** No. It
  creates a coroutine object; await or schedule it to run.
- **What does `await` do?** It waits for an awaitable result while allowing
  the event loop to run other ready tasks.
- **Why is `asyncio.sleep()` different from `time.sleep()`?** The async sleep
  yields control; the normal sleep blocks its thread.
- **Does `gather()` return results in completion order?** No. It returns them
  in the order of the awaitables passed to it.
- **Does asyncio alone parallelize a CPU-heavy Python loop across cores?**
  No. It helps coordinate concurrency, especially for I/O-bound work.
- **What happens when the timeout around a group expires?** The awaited
  operation is cancelled; still-pending gathered tasks may be cancelled too.

</details>

## Quick reference

| Expression | Meaning |
|---|---|
| `async def work(): ...` | Define a coroutine function. |
| `work()` | Create a coroutine object; the function body has not run yet. |
| `await work()` | Run/await the coroutine and receive its result. |
| `asyncio.run(main())` | Run a top-level coroutine from a regular script. |
| `asyncio.create_task(work())` | Schedule a coroutine to run as a Task. |
| `await asyncio.gather(a(), b())` | Run multiple awaitables concurrently and collect results in input order. |
| `await asyncio.sleep(seconds)` | Pause this coroutine without blocking the event-loop thread. |
| `await asyncio.wait_for(work(), timeout=seconds)` | Wait for an operation with a time limit. |

## Key takeaways

1. An `async def` call creates a coroutine; `await` or schedule it to run.
2. The event loop can switch tasks when a coroutine yields at an `await`.
3. `create_task()` schedules work; `gather()` runs a group and collects
   results.
4. `asyncio.sleep()` yields; `time.sleep()` blocks.
5. Asyncio is especially useful for I/O-bound concurrency—not automatic
   CPU-parallel execution.
6. A timeout is a deadline; understand which pending tasks may be cancelled.
