1. Operating System: Process vs Thread
This is the main topic for today.

First, understand one thing:

Your computer can run multiple applications simultaneously, such as:
- VS Code
- Chrome
- Spotify
- Terminal
- Python programs
But how does your computer manage all these programs?

The operating system (OS) manages them using processes and threads.
A. What is a Process?
A process is a program that is currently executing.

For example:

Suppose you open VS Code. Your operating system creates a process for it.

Similarly:
- Opening Chrome creates a process.
- Running a Python script creates a process.
- Opening Spotify creates a process.
A process has its own resources, including:
- Memory space
- Process ID (PID)
- Execution state
- Open files and other resources
Think of a process as an independent workspace.
eng.libretexts.org


Example in Python:
import osprint("My Process ID:", os.getpid())


os.getpid() returns the ID of the currently running process.
B. What is a Thread?
A thread is the smallest unit of execution within a process.

One process can have multiple threads working inside it.

For example, imagine Chrome:
- One thread handles user interface activities.
- Another handles background tasks.
- Another may handle network-related work.
These threads belong to the same process and share its memory and resources.
wasilzafar.com


C. Process vs Thread
This is an extremely important interview question.
Process	Thread
Independent execution unit	Execution unit inside a process
Has its own address space	Shares process address space
Generally heavier	Generally lighter
Communication can require IPC	Can communicate through shared data
More expensive to create	Usually cheaper to create
Real-life example:

Imagine a restaurant.
- Restaurant = Process
- Waiters = Threads
- Kitchen resources = Shared memory/resources
Multiple waiters can work simultaneously in the same restaurant, using shared resources.

Similarly, multiple threads can work inside one process.
D. What is PCB (Process Control Block)?
Whenever an operating system creates a process, it needs to maintain information about that process.

Where does it store that information?

In something called a Process Control Block (PCB).

Think of PCB as the identity card and record file of a process.

It stores information such as:
1. PID – Unique process identification number.
2. Process State – Running, waiting, ready, etc.
3. Program Counter – Address of the next instruction.
4. CPU Registers – Current CPU register values.
5. Scheduling Information – Priority and scheduling details.
6. Memory Information – Memory-management details.
7. I/O Information – Open files and allocated I/O resources.
wasilzafar.com


Why is PCB important?

Suppose your computer temporarily stops executing one process and starts another.

It needs to remember the previous process's execution information so it can resume it later.

PCB helps the operating system maintain that information.
E. Process States
A process doesn't continuously execute on the CPU.

It moves through different states during its lifetime.

Your handbook specifically mentions five states:
1. New: Process is being created.
2. Ready: Process is waiting for CPU time.
3. Running: CPU is executing the process.
4. Waiting: Process is waiting for an event, such as I/O completion.
5. Terminated: Process has finished execution.
tech-n-savvy.blogspot.com


Let's understand with an example:

Suppose you run:
print("Hello World")


- New: OS creates the process.
- Ready: It waits for CPU allocation.
- Running: CPU executes the Python instructions.
- Waiting: It may wait for an I/O operation if required.
- Terminated: Program finishes.
Remember: A process can move between running and ready or waiting multiple times. The diagram represents the common lifecycle, not necessarily a single straight path.
F. What is Context Switching?
This is another important concept.

Imagine your computer is running Chrome, VS Code and Spotify.

The CPU switches between different tasks so they can make progress.

Context switching means saving the current execution state of one process or thread and restoring the state of another.

Example:
1. CPU is executing Process A.
2. OS decides to execute Process B.
3. OS saves the execution information of A.
4. OS restores the saved information of B.
5. CPU starts executing B.
notes.yxy.ninja


Why does context switching have a cost?

Because the CPU and OS need to:
- Save the current execution state.
- Restore another execution state.
- Perform scheduling and management work.
During this work, useful application instructions aren't being executed.

This is called context-switch overhead.

Interview point: Too many unnecessary context switches can reduce system performance.
G. What is Shared Memory Between Threads?
Suppose you create two threads inside one Python process.

Both threads can access shared variables belonging to that process.

Example:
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


Both threads access the same count variable.

This is useful because threads can share data without needing separate process memory.

However, shared data also introduces a potential problem called a race condition,

<!--          os commoands.       -->
# Process Monitoring

## Commands Used

1. ps aux
2. top
3. ps aux | grep python

## Observations

- PID identifies a process.
- CPU percentage shows CPU usage.
- Memory percentage shows memory usage.
- Multiple processes run simultaneously.

## Conclusion

The operating system manages multiple processes
and provides tools to monitor their resource usage.