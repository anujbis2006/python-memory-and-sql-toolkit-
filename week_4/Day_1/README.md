# Week 4 · Day 1 — Operating Systems: Processes and Threads

This lesson explains how an operating system runs programs, switches CPU
time between them, and organizes work inside a program. It introduces
processes, threads, the Process Control Block (PCB), process states, context
switching, shared memory, race conditions, and basic process-monitoring
commands.

The goal is to understand both the concepts and how to observe processes on
your own computer. The examples need no third-party Python packages.

> **Big picture:** A process is a running program with its own resources.
> A thread is a path of execution inside a process. Threads in the same
> process share memory, which is useful but means shared updates may need
> protection.

## What you will learn

- What the operating system does when you start a program.
- How a process differs from a thread.
- What information the operating system tracks in a PCB.
- How processes move between common lifecycle states.
- What context switching is and why it has a cost.
- How threads share process memory.
- Why shared updates can create a race condition.
- How to inspect processes with `ps`, `top`, and `os.getpid()`.

## Contents

- [Start here](#start-here)
- [Day 1 files](#day-1-files)
- [Processes and threads](#processes-and-threads)
- [The Process Control Block](#the-process-control-block)
- [Process states](#process-states)
- [Context switching](#context-switching)
- [Shared memory and race conditions](#shared-memory-and-race-conditions)
- [Process monitoring](#process-monitoring)
- [How to run and practise](#how-to-run-and-practise)
- [Privacy and safety](#privacy-and-safety)
- [Quick reference](#quick-reference)

## Start here

1. Read [`notes.md`](./notes.md) for the lesson's concepts and examples.
2. Read [`os_practivcel_task.md`](./os_practivcel_task.md) for the terminal
   process-monitoring activity.
3. Use the diagrams and corrected code examples below to review the material.

## Day 1 files

| File | What it contains | How to use it |
|---|---|---|
| [`notes.md`](./notes.md) | Notes on processes, threads, the PCB, process states, context switching, shared memory, and process monitoring. | Read as the lesson outline. |
| [`os_practivcel_task.md`](./os_practivcel_task.md) | Practical `ps` and `top` commands, explanations of common columns, and questions. | Run the commands in a terminal and observe your own machine. |

## Processes and threads

### What is a process?

A **process** is a program that is currently running. When you start a Python
script, the operating system creates a process to run it. The process has its
own identity (a PID), address space, execution state, and resources such as
open files.

Think of a process as a separate workspace. One program can create more than
one process, and the operating system keeps those processes isolated from
each other by default.

### What is a thread?

A **thread** is a path of execution inside a process. A process starts with
at least one thread and may create more. Threads in the same process share
the process's memory and many resources, while each thread has its own
execution state and stack.

```mermaid
flowchart TD
    OS[Operating system]
    OS --> P1[Process A: Python program]
    OS --> P2[Process B: browser]
    P1 --> T1[Main thread]
    P1 --> T2[Worker thread]
    P1 --> T3[Worker thread]
    P2 --> T4[Browser thread]
    T1 -. share process memory .- T2
    T2 -. share process memory .- T3
```

### Process versus thread

| Feature | Process | Thread |
|---|---|---|
| What it is | A running program with its own process resources | A path of execution inside a process |
| Memory | Separate address space by default | Shares its process's memory with sibling threads |
| Identity | Has a process ID (PID) | Has a thread identity within its process |
| Communication | Separate processes commonly use IPC | Threads can communicate through shared in-process data |
| Creation and switching | Generally more resource-intensive | Generally lighter, but still has overhead |
| Main risk | Data exchange can require explicit IPC | Shared data needs synchronization to avoid races |

“Generally” matters: exact costs depend on the operating system, runtime, and
workload. Neither processes nor threads are automatically the right choice
for every problem.

### Restaurant analogy

- **Restaurant:** one process.
- **Waiters:** threads in that process.
- **Kitchen and supplies:** resources shared by those threads.

Several waiters can do different work in the same restaurant and use shared
resources. If two waiters update the same order at the same time without
coordination, they can conflict—similar to a race condition.

## The Process Control Block

The operating system needs a record of each process. This record is commonly
called a **Process Control Block (PCB)**. It stores information the operating
system needs to schedule, pause, resume, and manage the process.

| PCB information | What it tells the operating system |
|---|---|
| PID | Which process this record belongs to |
| Process state | Whether the process is ready, running, waiting, and so on |
| Program counter | Where execution should continue |
| CPU registers | The thread/process execution values that need preserving when paused |
| Scheduling information | Scheduling priority and related CPU scheduling data |
| Memory information | Information about the process's address space and memory |
| I/O and resource information | Open files and other allocated operating-system resources |

When the CPU switches from one process to another, the operating system saves
the outgoing execution state and restores the incoming state. The PCB is part
of the information used to manage that work.

## Process states

The lesson describes five common process states:

| State | Simple meaning |
|---|---|
| **New** | The operating system is creating the process. |
| **Ready** | The process can run, but is waiting for CPU time. |
| **Running** | Its instructions are currently executing on a CPU. |
| **Waiting** | It is waiting for an event, such as I/O to finish. |
| **Terminated** | It has finished or has been stopped. |

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Ready: created
    Ready --> Running: scheduler selects it
    Running --> Ready: time slice ends or it yields
    Running --> Waiting: waits for I/O or an event
    Waiting --> Ready: event completes
    Running --> Terminated: program finishes
    Terminated --> [*]
```

This is a simplified model, not a promise that every operating system uses
exactly these names internally. A process can move between running, ready,
and waiting many times before it terminates.

For example, a program might run instructions, request data from disk, wait
for that I/O, become ready again when the data arrives, and then run more
instructions.

## Context switching

A **context switch** is when the operating system stops running one process
or thread and resumes another. It needs to preserve the outgoing execution
state and restore the incoming state.

```mermaid
sequenceDiagram
    participant CPU
    participant OS as Operating system / scheduler
    participant A as Process A
    participant B as Process B
    CPU->>A: Execute A
    OS->>OS: Decide to schedule B
    OS->>A: Save A's execution state
    OS->>B: Restore B's saved state
    CPU->>B: Execute B
```

The switch takes work: the operating system saves and restores state and
makes a scheduling decision. During that work, the CPU is not executing the
application instructions that were the original goal. This is called
**context-switch overhead**.

Context switching is necessary for multitasking, but creating far more
threads or processes than a workload needs can increase memory use and
scheduling overhead.

## Shared memory and race conditions

### Threads share their process's data

Threads in one process can access shared variables. The notes show two
threads incrementing a shared `count`:

```python
import threading

count = 0

def update():
    global count
    count += 1

t1 = threading.Thread(target=update)
t2 = threading.Thread(target=update)
t1.start()
t2.start()
t1.join()
t2.join()
print(count)
```

- `count` is defined at module level and shared by both threads.
- `global count` means the function assigns to that module-level name.
- `Thread(target=update)` creates a thread that will call `update`.
- `start()` begins each thread.
- `join()` waits for each thread to finish before the main thread continues.

This short example illustrates shared state. Because each thread increments
only once, it is not a reliable demonstration that a wrong result will occur.
The timing of a race is nondeterministic.

### What is a race condition?

A race condition occurs when multiple threads access shared mutable state
and the result depends on the timing of their operations. An increment is a
read-modify-write operation; conceptually it can interleave like this:

```text
Shared count starts at 0

Thread A reads 0
Thread B reads 0
Thread A calculates 1
Thread B calculates 1
Thread A writes 1
Thread B writes 1

Two intended increments happened, but the result is 1 instead of 2.
```

That is a conceptual illustration, not a guaranteed output. A race may or
may not appear in a particular run. Use synchronization rather than hoping
for a particular thread schedule.

### Protect shared updates

A lock can make a critical section run by only one thread at a time:

```python
import threading

count = 0
lock = threading.Lock()

def update():
    global count
    with lock:
        count += 1
```

The `with lock:` statement acquires the lock before the update and releases
it when the block exits. For a meaningful count, both threads must use the
same lock around every update, and the main thread should `join()` both
threads before reading the final value.

Do not use the GIL as a replacement for a lock. Correct synchronization
should be explicit and should remain correct across Python implementations
and runtime versions.

## Process monitoring

The practical task uses Unix-style terminal tools commonly available on
macOS and Linux:

| Command | What it does |
|---|---|
| `ps aux` | Lists many active processes and resource columns. |
| `top` | Shows a live, updating process/resource view; press `q` to quit. |
| `ps aux \| grep '[p]ython'` | Filters the process list for Python commands without normally matching the grep command itself. |
| `ps -p <PID> -o pid,ppid,%cpu,%mem,stat,command` | Shows selected details for one process; replace `<PID>` with a real process ID. |

The precise flags and display can vary between operating systems. The
captured process list has intentionally not been copied into this guide:
live output can include usernames, command-line arguments, paths, and
currently running applications.

### Get the current Python process ID

The notes contain a compact example. Written with normal Python line breaks,
it is:

```python
import os

print("My process ID:", os.getpid())
```

`os.getpid()` returns the PID of the current Python process. You can compare
that number with the `PID` column in `ps` output while the program is still
running.

## How to run and practise

### Read the lesson notes

`notes.md` is a Markdown lesson, not a Python script. Open it in your editor
and follow the topics in order:

1. Process.
2. Thread.
3. Process versus thread.
4. PCB.
5. Process states.
6. Context switching.
7. Shared memory between threads.
8. Process monitoring.

### Try the monitoring commands

From the repository root, run:

```bash
ps aux | head
top
ps aux | grep '[p]ython'
```

`top` is interactive; press `q` to exit. If your operating system does not
support a command or option exactly as shown, check that operating system's
`ps`/`top` manual.

To see a Python process while monitoring it, run this in one terminal:

```bash
python3 -c 'import os, time; print("PID:", os.getpid()); time.sleep(30)'
```

While it waits, use another terminal to find its PID with `ps`. The demo
exits automatically after 30 seconds; press Ctrl+C in its terminal if you
want to stop it earlier.

### Review questions

1. What is the difference between a process and a thread?
2. Why does the operating system need to save process state?
3. Which state describes a process waiting for disk or network I/O?
4. Why does context switching have overhead?
5. Why can threads share data easily, and what risk does that introduce?
6. Why should a lock protect a shared read-modify-write operation?
7. Why is a PID from one run not a permanent identifier for the program?

## Privacy and safety

Process monitoring output is specific to the machine and moment when it was
captured. It may show account names, process arguments, file paths, and
applications. Do not copy a full `ps aux` or `top` listing into a public
repository or public question. Share only the smallest redacted excerpt
needed for troubleshooting.

Do not stop processes unless you know what they are and that it is safe to
stop them.

## Quick reference

| Concept | Remember |
|---|---|
| Process | A running program with its own process resources and identity. |
| Thread | An execution path inside a process. |
| PCB | Operating-system record of process execution and management data. |
| Ready | Able to run, waiting for CPU scheduling. |
| Running | Currently executing on a CPU. |
| Waiting | Paused until an event or I/O operation completes. |
| Context switch | Save one execution state and restore another. |
| Shared memory | Threads in one process can access the same process data. |
| Race condition | Timing-dependent result caused by concurrent access to shared state. |
| Lock | Synchronizes access to a critical section. |
| PID | Operating-system identifier for a process. |

## Main ideas to remember

1. The operating system manages processes and schedules their threads.
2. Processes have separate address spaces by default; threads share their
   process's memory.
3. The PCB helps the operating system track and resume process execution.
4. Processes move between lifecycle states; they do not continuously run on
   the CPU.
5. Context switches enable multitasking but consume time and resources.
6. Shared thread data can race; protect important updates with synchronization.
7. `ps` and `top` show changing, machine-specific information—avoid
   publishing unredacted output.
