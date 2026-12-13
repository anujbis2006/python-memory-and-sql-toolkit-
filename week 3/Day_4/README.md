# Week 3 · Day 4 — Async Queues, Workers, and Safe Task Control

This lesson builds on `asyncio` basics and shows how to coordinate many
asynchronous tasks. It uses a simple restaurant example: orders arrive, wait
in a queue, and are prepared by workers.

You can understand the ideas by reading this page alone, then run each small
example to see them in action. The code uses Python's standard library only;
there is no real API, database, or restaurant involved.

> **Big picture:** A queue holds work, workers handle it, a semaphore limits
> how many jobs run at once, and cancellation lets tasks stop cleanly when
> their result is no longer needed.

## What you will learn

- How an asynchronous FIFO queue works.
- What producers and consumers do.
- Why `task_done()` and `join()` work together.
- How a semaphore limits concurrency.
- What task cancellation means and how to clean up safely.
- How `asyncio.gather()` behaves when one task raises an exception.
- How to keep successful results when part of a group fails.
- How the queue, semaphore, cancellation, and exception-handling patterns fit
  together in one program.

## Contents

- [Start with the restaurant picture](#start-with-the-restaurant-picture)
- [Key words in simple language](#key-words-in-simple-language)
- [How the pieces fit together](#how-the-pieces-fit-together)
- [All Day 4 files](#all-day-4-files)
- [Run the examples](#run-the-examples)
- [Important rules](#important-rules)
- [Practice and self-check](#practice-and-self-check)
- [Quick reference](#quick-reference)

## Start with the restaurant picture

Think of a restaurant:

| Restaurant | Program |
|---|---|
| Waiter writes down an order | A producer creates work |
| Order counter holds tickets | An `asyncio.Queue` holds work items |
| Kitchen staff take tickets | Consumers get work from the queue |
| Staff prepare orders | Worker coroutines process items |
| The manager knows all tickets are finished | `queue.join()` waits for all work to be marked done |

The queue separates **creating work** from **doing work**. A producer can add
orders without needing to know which consumer will handle each one.

## Key words in simple language

| Term | Simple meaning |
|---|---|
| Queue | A place to wait for work items until a worker is ready. |
| FIFO | “First In, First Out”: the earliest queued item is taken first. |
| Producer | Code that creates work and adds it to the queue. |
| Consumer / worker | Code that removes work from the queue and processes it. |
| `await queue.put(item)` | Add an item; if a bounded queue is full, wait for space. |
| `await queue.get()` | Get the next item; if the queue is empty, wait for work. |
| `queue.task_done()` | Tell the queue that one item taken from it has finished processing. |
| `await queue.join()` | Wait until every queued item has had a matching `task_done()`. |
| Semaphore | A counter that allows only a fixed number of tasks into a section at once. |
| Cancellation | A request for a running task to stop at a safe opportunity. |
| Exception | A signal that an operation failed; it can be raised or returned as a result. |

> **Important:** `asyncio.Queue` is for coordinating async tasks in an event
> loop. It is not a durable database or a queue shared between separate
> computers. If a real background job must survive a program restart, use
> persistent storage or a message broker designed for that purpose.

## How the pieces fit together

### Producer and consumers

```mermaid
flowchart LR
    P[Producer creates orders] -->|put order| Q[(Async queue)]
    Q -->|get next order| W1[Consumer 1]
    Q -->|get next order| W2[Consumer 2]
    W1 -->|task_done| J[Queue tracks unfinished work]
    W2 -->|task_done| J
    J -->|unfinished count reaches zero| M[queue.join returns]
```

In the order example, one producer adds five orders. Two consumers take orders
and process them. They can work at the same time, so one worker can prepare an
order while the producer or another worker continues.

### Work limits with a semaphore

```mermaid
flowchart TD
    A[Create 10 product-fetch tasks] --> S{Semaphore has 3 permits}
    S -->|permit available| R[Up to 3 fetches run]
    R -->|fetch completes and releases permit| S
    S -->|no permit available| W[Other tasks wait]
    W -->|a permit is released| R
```

The semaphore does not delete extra tasks. It makes them wait until a permit
is available. With ten requests, a limit of three, and a two-second simulated
wait, at most three fetches are active together; the run takes about four
groups of waits (roughly eight seconds).

### Cancellation lifecycle

```mermaid
sequenceDiagram
    participant Main
    participant Task
    Main->>Task: task.cancel()
    Note over Main,Task: This requests cancellation; it does not force-kill the task
    Task->>Task: Next await receives CancelledError
    Task->>Task: Run cleanup in finally
    Task-->>Main: Cancellation is raised to the awaiter
    Main->>Main: Catch CancelledError if needed
```

Cancellation is cooperative. A task normally sees `asyncio.CancelledError`
when it reaches an `await`. It should release resources in `finally` or with
async context managers. If it catches `CancelledError` to clean up, it should
usually raise it again so cancellation is not silently hidden.

## All Day 4 files

| File | Main idea | What happens when you run it |
|---|---|---|
| [`asyncio_Queue.py`](./asyncio_Queue.py) | Producer-consumer queues and semaphore limits. | Two workers process five orders; then a semaphore limits ten simulated product fetches to three at a time. |
| [`Semaphore.py`](./Semaphore.py) | Explains semaphores and compares them with queues. | Concept notes, a restaurant analogy, and sample output for limiting 100 product jobs to ten at a time. |
| [`Cancellation_basics.py`](./Cancellation_basics.py) | Cancellation, cleanup, and FIFO queue order. | Cancels an order task, shows cleanup, then prints three orders in queue order. |
| [`gather_with_exeception.py`](./gather_with_exeception.py) | Partial failures with `gather()` and cancellation of a download. | Two API calls succeed, the offers call fails and is reported; then a download task is cancelled. |
| [`practcie.py`](./practcie.py) | Runs many product jobs with a semaphore limit. | Runs 100 simulated jobs with at most ten active at a time. |
| [`asyncio_pattern.py`](./asyncio_pattern.py) | Combines the main Day 4 patterns in one script. | Demonstrates partial API failures, cancellation, a producer-consumer queue, and a semaphore limit in sequence. |

> **Filename note:** `gather_with_exeception.py` has “exeception” in its
> existing filename. The run command below keeps that exact spelling so it
> works without renaming the file.

## File-by-file guide

<details>
<summary><strong>1. asyncio_Queue.py — producers, consumers, and a semaphore</strong></summary>

This file contains two examples.

**Example A: orders with an asynchronous queue**

1. `producer()` creates `Order-1` through `Order-5` and adds each with
   `await queue.put(order)`.
2. Two consumer tasks wait for an order with `await queue.get()`.
3. Each consumer simulates preparation with `await asyncio.sleep(2)`.
4. In a `finally` block, the consumer calls `queue.task_done()` for the item
   it took—even if processing exits unexpectedly.
5. The main coroutine waits for the producer, then calls `await queue.join()`
   to wait for all five orders to finish.
6. Once no work remains, it cancels the consumers, which would otherwise
   wait forever for another order.

`queue.join()` depends on correct task accounting. Every successful `get()`
that represents work must eventually have one matching `task_done()`. Calling
`task_done()` too many times raises `ValueError`.

The exact order of print messages can vary because the producer and two
consumers run concurrently. FIFO means the next items are removed from the
queue in insertion order; it does not mean every completion message must
appear in a fixed order.

**Example B: limit product fetches**

The second `main()` creates ten product-fetch coroutines and a semaphore
with three permits. `async with semaphore` acquires a permit before the
simulated fetch and releases it afterwards, including if the coroutine exits
with an error or cancellation. No more than three fetches are inside that
section at once.

The file has two separate `asyncio.run(main())` calls. They run one after the
other: first the queue example, then the semaphore example.

</details>

<details>
<summary><strong>2. Semaphore.py — why limit access to a resource?</strong></summary>

This file is a concept-and-output note; running it prints nothing. It describes
a service with a limit on simultaneous external API requests. A semaphore can
make excess tasks wait instead of sending every request at once. The
restaurant-table analogy explains the idea, while the sample output shows
100 products being handled ten at a time.

The file also contrasts a queue and a semaphore:

| Queue | Semaphore |
|---|---|
| Holds pending items of work. | Limits how many tasks can access a resource at once. |
| Answers: “What work is waiting?” | Answers: “How many tasks may run this part now?” |
| Uses `put()` and `get()`. | Uses `acquire()` / `release()`, usually via `async with`. |

For runnable code, see `asyncio_Queue.py` (limit three fetches),
`practcie.py` (100 jobs, limit ten), or the combined
`asyncio_pattern.py` example.

</details>

<details>
<summary><strong>3. Cancellation_basics.py — ask a task to stop safely</strong></summary>

`process_order()` starts an order, waits, handles `asyncio.CancelledError`,
and re-raises it. Its `finally` block prints a cleanup message whether the
task finishes normally or is cancelled.

The main coroutine starts the order task, waits one second, and calls
`order_task.cancel()`. It then awaits the task and catches the cancellation
so the script can continue. Finally, it demonstrates FIFO by adding and
removing three queue items.

Cancellation does not instantly destroy the task. The task gets a chance to
respond at an await point, perform cleanup, and finish cancellation. For
payments or other important operations, cancellation must be designed
carefully: a user's connection closing does not necessarily mean a payment
should be abandoned without checking its state.

</details>

<details>
<summary><strong>4. gather_with_exeception.py — keep successes when one call fails</strong></summary>

The program starts three simulated API calls with `asyncio.gather()`:

- `get_products()` succeeds with a product list.
- `get_user()` succeeds with a user name.
- `get_offers()` raises `RuntimeError("Offers API failed")`.

With `return_exceptions=True`, `gather()` puts the exception in the results
list instead of immediately raising it. The loop checks each result and
prints either `Success:` or `Error:`. This lets a page use the successful
product and user data even though offers failed.

The bottom of the file also starts a simulated download, requests cancellation
after two seconds, awaits the task, and catches `CancelledError`. Awaiting
the cancelled task makes the parent observe that cancellation has completed.

</details>

<details>
<summary><strong>5. practcie.py — 100 jobs with a concurrency limit of 10</strong></summary>

This script creates 100 product-fetch tasks. Each task enters
`async with semaphore`, waits for two seconds to simulate I/O, and leaves the
protected section. The semaphore has ten permits, so at most ten tasks are
inside the fetch section at once; the remaining tasks wait for a permit.

The script uses `asyncio.gather()` to wait for all tasks and prints the total
completed count. With ten tasks per group and a two-second wait, the work
takes about ten groups, or roughly 20 seconds. The actual elapsed time can
vary. The filename is spelled `practcie.py` in the folder, so the run command
uses that exact spelling.

</details>

<details>
<summary><strong>6. asyncio_pattern.py — all four patterns in one program</strong></summary>

The `main()` coroutine runs four examples one after another:

1. **Gather and exceptions:** three one-second operations run concurrently;
   two return success and the offers operation raises `ValueError`. With
   `return_exceptions=True`, the error appears as one result while successes
   are still printed.
2. **Cancellation:** a ten-second task is cancelled after one second. The
   task reports cancellation, runs its `finally` cleanup, and the main
   coroutine handles the cancellation.
3. **Producer and consumer:** one producer adds five orders to a queue and
   one consumer processes them. The consumer calls `task_done()` for every
   order; `queue.join()` waits for all five before the consumer is cancelled.
4. **Semaphore:** ten one-second product fetches are scheduled, with only
   three allowed into the protected section at a time.

The four examples run sequentially because `main()` awaits each one before
starting the next. Inside the gather and semaphore examples, their own
individual tasks overlap. Output order for concurrent tasks may vary.

</details>

## Run the examples

Run these commands from the **repository root**. Use Python 3; no packages
need to be installed.

```bash
python3 "week 3/Day_4/asyncio_Queue.py"
python3 "week 3/Day_4/Semaphore.py"
python3 "week 3/Day_4/Cancellation_basics.py"
python3 "week 3/Day_4/gather_with_exeception.py"
python3 "week 3/Day_4/practcie.py"
python3 "week 3/Day_4/asyncio_pattern.py"
```

The queue-and-semaphore example takes several seconds because it simulates
order preparation and product requests. Times and the order of concurrent
messages can vary slightly.
`Semaphore.py` runs without output because it contains explanatory comments
and sample output only. `practcie.py` takes about 20 seconds because it runs
100 two-second jobs with a maximum of ten active at once.

## Important rules

### Queue rules

- Use `await queue.put(item)` to add work.
- Use `item = await queue.get()` to take work.
- Call `queue.task_done()` once after each item is fully processed.
- Use `await queue.join()` when you need to wait for all queued work to
  finish.
- `queue.qsize()` and `queue.empty()` describe the queue at that moment.
  Avoid checking them and then assuming the queue cannot change before your
  next operation; prefer `await queue.get()` when you need an item.
- If producers can outpace consumers, consider a bounded queue such as
  `asyncio.Queue(maxsize=100)`. Producers then wait when the queue is full,
  applying **backpressure** instead of allowing an unlimited backlog.
- A consumer waiting on an empty queue needs a shutdown plan. This lesson
  cancels its worker tasks after `queue.join()` completes.

### Semaphore rules

- A semaphore limits how many tasks can enter a section at once.
- Put the protected operation inside `async with semaphore` so the permit is
  released automatically.
- A semaphore limit is not a queue of completed results, and it does not
  reduce how many coroutines you create; it limits how many enter the guarded
  section concurrently.

### Cancellation rules

- `task.cancel()` requests cancellation; it is not a forceful kill.
- Await the task when you need to observe its final result or cancellation.
- Use `try/finally` or context managers to clean up resources.
- Do not swallow `CancelledError` accidentally. Clean up, then normally
  re-raise it.

### `gather()` and errors

| Call style | Behavior |
|---|---|
| `await asyncio.gather(a(), b())` | If an awaitable raises, the exception is raised to the caller. Other submitted awaitables are not automatically cancelled just because one failed; they may continue running. |
| `await asyncio.gather(a(), b(), return_exceptions=True)` | Exceptions are returned in the result list beside successful values. Check each result before using it. |

`return_exceptions=True` is useful when partial results are acceptable. If
the whole operation must fail when any component fails, use the default
behavior and handle the exception at the right boundary.

## Practice and self-check

Try these small changes:

1. Change the queue producer to create eight orders. Do both consumers still
   finish every order before the program moves on?
2. Change `asyncio.Semaphore(3)` to `asyncio.Semaphore(1)`. How does the
   product-fetch output change?
3. Put `queue = asyncio.Queue(maxsize=2)` in the queue example. What happens
   when the producer creates work faster than consumers process it?
4. Change the offers function to return a list instead of raising. What does
   the error-handling loop print?
5. Remove the `raise` after catching `CancelledError` in `process_order()`.
   Why can hiding cancellation make task management confusing?
6. Compare the output of `asyncio_Queue.py` and `practcie.py`. Which one
   stores pending items in a queue, and which one limits active work?

<details>
<summary><strong>Quick answers</strong></summary>

- **What order does a FIFO queue return items in?** The order they were added.
- **Does `queue.join()` remove items?** No. It waits for the unfinished-work
  counter to reach zero.
- **What does `task_done()` mean?** One item retrieved from the queue has
  completed processing.
- **What does a semaphore value of 3 allow?** Up to three tasks in its
  protected section at a time.
- **Does `cancel()` immediately kill a coroutine?** No. It requests
  cancellation, which is delivered at a cancellation opportunity.
- **What does `return_exceptions=True` change?** Exceptions become entries in
  the gathered result list, so successful results can still be handled.

</details>

## Quick reference

| Code | Purpose |
|---|---|
| `asyncio.Queue()` | Create an in-memory queue for async tasks. |
| `await queue.put(item)` | Add an item; wait if a bounded queue is full. |
| `item = await queue.get()` | Get an item; wait if the queue is empty. |
| `queue.task_done()` | Mark one retrieved item as finished. |
| `await queue.join()` | Wait until every queued item is marked finished. |
| `asyncio.create_task(coro())` | Schedule a coroutine as a Task. |
| `task.cancel()` | Request cancellation of a task. |
| `asyncio.Semaphore(n)` | Limit a section to at most `n` concurrent tasks. |
| `async with semaphore:` | Acquire a permit and release it safely afterwards. |
| `asyncio.gather(..., return_exceptions=True)` | Collect results and exceptions together. |

## Main ideas to remember

1. A queue lets producers and consumers work independently.
2. `task_done()` and `queue.join()` provide queue work accounting.
3. A semaphore limits active work; it does not remove or complete waiting
   tasks.
4. Cancellation is a request. Give tasks a chance to clean up.
5. `gather()` can return useful partial results when
   `return_exceptions=True`.
6. The examples use in-memory, simulated work. Production systems need
   deliberate choices for durability, retries, timeouts, and failure handling.
