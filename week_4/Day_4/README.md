# Week 4, Day 4: Thread Synchronization

This lesson explains all four Day 4 files and the synchronization ideas they
demonstrate. It starts with shared data and race conditions, then compares a
lock, a semaphore, and a condition variable. The producer-consumer program
brings those ideas together in a bounded-buffer example.

## What you will learn

- Why threads need synchronization when they share data.
- What a race condition and a critical section are.
- How a `threading.Lock` protects an update.
- How a semaphore limits the number of threads using a resource.
- How a `threading.Condition` lets threads wait for a state change.
- Why condition waits belong inside a `while` loop.
- How producer and consumer threads coordinate through a bounded queue.

## Files in this lesson

| File | Purpose |
|---|---|
| [`README.md`](./README.md) | This guide with concepts, diagrams, commands, and examples. |
| [`Synchronization.py`](./Synchronization.py) | Text notes about synchronization, race conditions, critical sections, and locks. It is a notes file, so running it prints nothing. |
| [`race_demo.py`](./race_demo.py) | Compares shared-counter updates without a lock and with a lock. |
| [`semaphore.py`](./semaphore.py) | Uses a semaphore with three permits to limit how many student threads use a resource at once. |
| [`producer_consumer_problem.py`](./producer_consumer_problem.py) | Uses a bounded `deque` and a condition variable to coordinate one producer and one consumer. |

## 1. Why synchronization matters

Threads in one process share its memory. This is useful because they can
communicate through shared objects, but it also means that their operations
can overlap. If two threads read and update the same value without
coordination, the result can depend on their timing.

```mermaid
flowchart LR
    A[Thread A] --> C[Shared data]
    B[Thread B] --> C
    C --> D{How is access controlled?}
    D -->|No protection| E[Interleaving may cause a race]
    D -->|Lock| F[One thread enters the critical section]
    D -->|Semaphore| G[Up to N threads enter]
    D -->|Condition| H[Wait until shared state is ready]
```

Synchronization tools solve different problems:

| Tool | Main job | Typical example |
|---|---|---|
| Lock / mutex | Allow one thread at a time into a critical section. | Updating a shared counter. |
| Semaphore | Allow up to a fixed number of threads to use a resource. | Three workers share three devices. |
| Condition variable | Let threads wait until shared state changes. | A consumer waits while a buffer is empty. |

## 2. Core terms

| Term | Meaning |
|---|---|
| Shared data | Data that more than one thread can read or change. |
| Race condition | A result that depends on the timing or order of overlapping operations. |
| Critical section | Code that reads or changes shared state and needs coordination. |
| Lock / mutex | A synchronization primitive that provides exclusive access to a protected region. |
| Semaphore permit | One unit of allowed access. The semaphore starts with a fixed number of permits. |
| Condition variable | A wait/notify mechanism associated with a lock. Threads use it to coordinate around a condition in shared state. |
| `start()` | Starts a thread's target function. |
| `join()` | Makes the calling thread wait for another thread to finish. |

## 3. `Synchronization.py`: the ideas in notes

This file is a text lesson rather than an executable demonstration. It
describes:

1. **Synchronization**: coordinating concurrent threads that use the same
   resource.
2. **Race conditions**: unexpected outcomes caused by unsynchronized access.
3. **Critical sections**: the parts of code that access shared data.
4. **Mutexes and locks**: a way to make only one thread at a time enter a
   protected section.

The bank-balance example in the notes shows why coordination matters. If two
threads both read the same old balance before either writes its update, one
update can overwrite the other.

Running the notes file is valid Python because its content is comments, but
it produces no output:

```bash
python3 "week_4/Day_4/Synchronization.py"
```

## 4. `race_demo.py`: unsafe and protected counter updates

The script launches four threads. Each thread increments a shared counter
1,000 times, so the correct total after all threads finish is:

```text
4 threads * 1,000 increments = 4,000
```

### Without a lock

The `unsafe_increment()` function performs three separate actions:

```python
old_value = counter
time.sleep(0)
counter = old_value + 1
```

The sleep gives another thread an opportunity to run between the read and
write. For example:

```text
counter starts at 0

Thread A reads 0
Thread B reads 0
Thread A writes 1
Thread B writes 1

Two increments were attempted, but counter is only 1.
```

This lost update is a race condition. The exact unlocked result varies across
runs and environments; it is not guaranteed to be a particular number.

### With a lock

```python
with lock:
    counter += 1
```

The `with` statement acquires the lock before the update and releases it when
the block ends, even if the block exits with an exception. Only one thread
can perform the protected increment at a time. After all four threads are
joined, the locked result should be exactly `4000`.

```mermaid
sequenceDiagram
    participant A as Thread A
    participant L as Lock
    participant B as Thread B
    A->>L: acquire
    L-->>A: acquired
    B->>L: acquire
    Note over B,L: B waits while A owns the lock
    A->>A: update counter
    A->>L: release
    L-->>B: acquired
    B->>B: update counter
    B->>L: release
```

### Run it

```bash
python3 "week_4/Day_4/race_demo.py"
```

Example:

```text
Without Lock: 1073
With Lock: 4000
```

`1073` is one observed run, not a promised result. The important comparison
is that the unlocked value can vary, while the locked total should be `4000`.
The Python GIL does not make compound shared-state updates automatically
correct; the lock makes the intended critical section explicit.

## 5. `semaphore.py`: limiting access to three resources

The program creates:

```python
semaphore = threading.Semaphore(3)
```

The initial value `3` represents three available permits. Six student
threads are started, but only three can be inside the `with semaphore:` block
at once.

```mermaid
flowchart LR
    T[Six student threads] --> S[Semaphore with 3 permits]
    S --> A[At most 3 threads use the resource]
    A -->|release permit when done| S
    S --> W[Waiting threads can enter]
```

The `with` block acquires a permit on entry and releases it on exit. When one
student finishes and releases a permit, a waiting student can enter.

### Run it

```bash
python3 "week_4/Day_4/semaphore.py"
```

There are six `is using a computer` messages and six `finished` messages.
Their order can vary. The invariant is that no more than three threads hold
the semaphore at once; the program does not promise a particular waiting
order.

The example sleeps for two seconds while each student is using a computer.
This makes the groups easier to observe, but the output's exact ordering is
controlled by thread scheduling.

## 6. `producer_consumer_problem.py`: a bounded buffer and a condition

The program has one producer, one consumer, and a shared `deque` buffer with
a maximum capacity of three. The producer makes items `1` through `5`; the
consumer removes five items.

```mermaid
flowchart LR
    P[Producer] -->|append when space exists| B[Shared deque<br/>capacity 3]
    B -->|popleft when not empty| C[Consumer]
    P -->|wait while full| W[Condition wait]
    C -->|wait while empty| W
    P -->|notify after producing| C
    C -->|notify after consuming| P
```

### Buffer rules

| Buffer state | Producer behavior | Consumer behavior |
|---|---|---|
| Empty | Can append an item. | Waits until an item is available. |
| Partially full | Can append if there is capacity. | Can remove an item. |
| Full (3 items) | Waits until the consumer removes an item. | Can remove an item. |

### Producer workflow

1. Enter `with condition:` to acquire the condition's associated lock.
2. While the buffer is full, call `condition.wait()`.
3. Append the next item and print that it was produced.
4. Call `condition.notify()` to wake one waiting thread.
5. Leave the `with` block, releasing the lock.
6. Sleep briefly before the next iteration.

### Consumer workflow

1. Enter `with condition:` to acquire the same lock.
2. While the buffer is empty, call `condition.wait()`.
3. Remove the oldest item with `buffer.popleft()`.
4. Print the consumed item and notify a waiting thread.
5. Leave the `with` block and sleep briefly.

### Why `while`, not `if`?

After `wait()` returns, the thread must check the condition again. Another
thread may have changed the buffer before the awakened thread reacquires the
lock. A condition notification is a wake-up hint; it does not guarantee that
the condition is still true.

`condition.wait()` releases the associated lock while waiting and reacquires
it before returning. This lets the other thread enter the critical section
and update the buffer.

### Run it

```bash
python3 "week_4/Day_4/producer_consumer_problem.py"
```

Example output:

```text
Produced: 1
Consumed: 1
Produced: 2
Consumed: 2
Produced: 3
Produced: 4
Consumed: 3
Produced: 5
Consumed: 4
Consumed: 5
All items processed
```

Thread scheduling can change how production and consumption lines interleave.
The reliable result is that every item from 1 through 5 is produced and
consumed once, the buffer never grows beyond three items, and both threads
finish.

## 7. Compare the synchronization tools

| Question | Lock | Semaphore | Condition |
|---|---|---|---|
| What does it control? | Exclusive access to a critical section. | A maximum number of concurrent users. | Waiting until shared state meets a condition. |
| How many can proceed? | One lock owner. | Up to its permit count. | Threads proceed when the condition predicate is true. |
| Example in this folder | `race_demo.py` | `semaphore.py` | `producer_consumer_problem.py` |
| Main operation | `with lock:` | `with semaphore:` | `wait()` / `notify()` while holding the condition lock. |

Quick memory aid:

```text
Lock       = one thread at a time
Semaphore  = up to N threads at a time
Condition  = wait until shared state is ready
```

## 8. Run every Day 4 example

Run each command from the repository root:

```bash
python3 "week_4/Day_4/Synchronization.py"
python3 "week_4/Day_4/race_demo.py"
python3 "week_4/Day_4/semaphore.py"
python3 "week_4/Day_4/producer_consumer_problem.py"
```

The first file is notes and prints nothing. The other three start threads and
wait for them with `join()` before the main program exits.

## 9. Common mistakes

- **Assuming the GIL removes races:** compound operations on shared state
  still need a clear synchronization strategy.
- **Forgetting to release a lock:** prefer `with lock:` so release happens
  when the block exits.
- **Using `if` around a condition wait:** use `while` to recheck the
  predicate after waking.
- **Confusing a semaphore with a mutex:** a semaphore can allow several
  simultaneous users; a mutex/lock protects one-at-a-time access.
- **Expecting a fixed thread output order:** scheduling can interleave
  messages differently across runs.
- **Not joining threads:** the main program should wait for its worker
  threads when their work is required to finish.

## Practice questions

1. Why can two threads lose an increment when both update `counter` without
   the lock?
2. What final value should the locked counter have, and how is it calculated?
3. How many student threads can be inside the semaphore block at once?
4. Why does the consumer wait when the buffer is empty?
5. Why does the producer wait when the buffer already contains three items?
6. What does `condition.notify()` do, and what does it not guarantee?
7. Why is the condition checked again after `wait()` returns?
8. Which Day 4 file is notes only rather than a runnable demonstration?

## Summary

- Threads share memory, so shared data must be protected or coordinated.
- A lock makes a critical section exclusive.
- A semaphore limits simultaneous access to a resource.
- A condition variable coordinates threads around a shared-state predicate.
- A bounded buffer needs the producer to wait when full and the consumer to
  wait when empty.
- Thread output order is nondeterministic, but the program's safety
  invariants should still hold.
