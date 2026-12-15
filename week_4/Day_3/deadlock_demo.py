# What is Deadlock?
# Imagine two people:
# - Person A has Book 1 and needs Book 2.
# - Person B has Book 2 and needs Book 1.
# Neither person is willing to release their current book. Both keep waiting.

# This situation is called Deadlock.

# In Operating Systems:

# A deadlock is a situation in which two or more processes or threads wait indefinitely for resources held by one another.

# Understand with a programming example
# Suppose we have:
# - Lock A
# - Lock B
# - Thread 1
# - Thread 2
# Thread 1:
# 1. Acquires Lock A.
# 2. Tries to acquire Lock B.
# 3. Waits because Thread 2 has Lock B.
# Thread 2:
# 1. Acquires Lock B.
# 2. Tries to acquire Lock A.
# 3. Waits because Thread 1 has Lock A.
# Now both are waiting for each other.
# Deadlock situation
# Thread 1

# Holds Lock A

# Waits for Lock B


# Thread 2

# Holds Lock B

# Waits for Lock A



# Circular waiting
# Neither thread can proceed.

# 2. Four Coffman Conditions
# This is one of the most important deadlock concepts.

# A deadlock can occur only when all four conditions exist simultaneously.
# Condition 1: Mutual Exclusion
# A resource can be used by only one process or thread at a time.

# Example: Only one thread can hold a particular mutex lock.
# Condition 2: Hold and Wait
# A process holds one resource while waiting for another resource.

# Example: Thread 1 holds Lock A but waits for Lock B.
# Condition 3: No Preemption
# A resource cannot be forcibly taken away; it must be released voluntarily by the process holding it.

# Example: The OS or another thread cannot simply take the mutex away from its owner.
# Condition 4: Circular Wait
# A circular chain exists in which each process waits for a resource held by the next process.

# Example:
# - P1 waits for P2.
# - P2 waits for P3.
# - P3 waits for P1.

# Easy trick to remember:
# Condition	Remember it as
# Mutual Exclusion	One at a time
# Hold and Wait	Holding one, waiting for another
# No Preemption	Cannot forcibly take
# Circular Wait	Waiting in a circle
# Interview answer: Deadlock requires mutual exclusion, hold and wait, no preemption and circular wait. If we break even one of these conditions, we can prevent that deadlock.
# 3. How to prevent Deadlock – Lock Ordering
# One simple method is to always acquire locks in the same order.

# For example:
# - Thread 1 acquires A, then B.
# - Thread 2 also acquires A, then B.
# This prevents the circular waiting pattern caused by inconsistent lock ordering.
# Create deadlock_demo.py
# We'll implement the safe lock-ordering solution. It demonstrates two threads needing both locks without deliberately freezing your program.


import threading

lock_a = threading.Lock()
lock_b = threading.Lock()


def task(name):
    print(name, "waiting for locks")

    # Always acquire A before B
    with lock_a:
        print(name, "acquired Lock A")

        with lock_b:
            print(name, "acquired Lock B")
            print(name, "working safely")

    print(name, "released locks")


t1 = threading.Thread(target=task, args=("Thread 1",))
t2 = threading.Thread(target=task, args=("Thread 2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads completed!")

# Output:
# Thread 1 waiting for locks
# Thread 1 acquired Lock A
# Thread 1 acquired Lock B
# Thread 1 working safely
# Thread 1 released locks
# Thread 2 waiting for locks
# Thread 2 acquired Lock A
# Thread 2 acquired Lock B
# Thread 2 working safely
# Thread 2 released locks

# Output order may vary, but both threads should complete.

# What did we fix?

# Earlier, one thread could acquire A then B, while another acquired B then A. Now both follow A then B.

# This removes the circular-wait condition for these locks.
# 4. What is IPC?
# IPC stands for Inter-Process Communication.

# It is a mechanism that allows two or more processes to communicate and exchange data.

# Why do we need it?

# Imagine:
# - Process A is calculating some result.
# - Process B needs that result.
# - They are separate processes, so they need a way to exchange information.
# IPC provides that communication.

# Some common IPC mechanisms:
# IPC method	Purpose
# Pipe	Transfers data between processes
# Shared Memory	Processes access a shared memory region
# Message Queue	Processes exchange messages
# Socket	Communication between processes, possibly across computers