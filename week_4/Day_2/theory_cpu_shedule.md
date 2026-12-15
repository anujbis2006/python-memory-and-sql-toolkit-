Operating Systems: CPU Scheduling
1. First understand: What is CPU Scheduling?
Imagine your computer is running these applications simultaneously:
- Chrome
- VS Code
- Spotify
- Python program

All these programs need CPU time to execute their instructions.

But the CPU has limited processing capacity. So, the operating system needs to decide:

Which process should get the CPU first, and which process should wait?

This decision-making mechanism is called CPU Scheduling.

The OS uses a component called the CPU Scheduler to select a process from the ready queue.
mohitmishra786.github.io


Understand with a real-life example
Imagine five students are waiting outside a teacher's office.

The teacher can attend only one student at a time.

Now the teacher needs a rule:
- Should the student who arrived first go first?
- Should the student with the shortest work go first?
- Should everyone get an equal amount of time?
These different rules are similar to CPU scheduling algorithms.

There are four major algorithms in your roadmap today.


# 2. FCFS – First Come First Serve

Algorithm 1
FCFS stands for First Come First Serve.

It is one of the simplest CPU scheduling algorithms.

Definition: The process that arrives first gets the CPU first.

Think of it like standing in a queue at a ticket counter.

Whoever comes first gets served first.

Example
Suppose we have three processes:
Process	Arrival Time	Burst Time
P1	0	5
P2	0	3
P3	0	1
First understand two terms:
- Arrival Time (AT): When a process enters the ready queue.
- Burst Time (BT): How much CPU execution time a process needs.
All three arrive at time 0. So their order is P1, P2, P3.

The execution will be:
FCFS Gantt Chart
P1
5 units

P2
3 units

P3
1 unit


0

5

8

9


Explanation:
# 1. P1 executes from 0 to 5.
# 2. P2 executes from 5 to 8.
# 3. P3 executes from 8 to 9.
That's it.
Advantages of FCFS
- Simple to implement.
- Easy to understand.
- Processes are served in arrival order.
Disadvantages
- A short process may have to wait behind a long process.
- Can cause the Convoy Effect.
What is Convoy Effect?

Suppose a process needs 20 seconds and another needs only 2 seconds.

If the 20-second process arrives first, the shorter process must wait.

This increases waiting time.

# SJF – Shortest Job First

SJF stands for Shortest Job First.

Definition: The process having the smallest CPU burst time gets executed first.

Think about a shop where customers with smaller orders are served first.

Let's use the same example.
Process	Burst Time
P1	5
P2	3
P3	1
Now arrange them according to the smallest burst time:
1. P3 = 1
2. P2 = 3
3. P1 = 5



Advantages

- Can provide minimum average waiting time when burst times are known and all processes are available.

- Short processes finish quickly.

Disadvantages

- Long processes may wait for a long time.

- Actual CPU burst time is not always known beforehand.

Important: SJF can be preemptive or

non-preemptive. The example above is

non-preemptive SJF. In the preemptive version, commonly called Shortest Remaining Time First (SRTF), a newly arrived shorter job can interrupt the running process.

# Round Robin (RR)

Algorithm 3 · Important
This is probably the most important algorithm to understand today.

Round Robin is a scheduling algorithm where each process gets a fixed amount of CPU time in turn.

This fixed time is called Time Quantum.

Think of a group of students sharing one computer.

Every student gets two minutes to use it. When their time is over, the next student gets their turn.

This continues until everyone finishes.

What is Time Quantum?
Time Quantum is the maximum CPU time allocated to a process during one turn.

For example:
- Time Quantum = 2 milliseconds.
- P1 gets 2 milliseconds.
- Then P2 gets 2 milliseconds.
- Then P3 gets 2 milliseconds.
- If P1 still has work remaining, it goes back into the ready queue.

Let's solve an example
Consider:
Process	Arrival Time	Burst Time
P1	0	5
P2	0	3
P3	0	1
Time Quantum = 2

Initially:
- P1 needs 5 units.
- P2 needs 3 units.
- P3 needs 1 unit.
Execution:

Round 1
- P1 executes for 2 units. Remaining = 3.
- P2 executes for 2 units. Remaining = 1.
- P3 executes for 1 unit. Finished.
Round 2
- P1 executes for 2 units. Remaining = 1.
- P2 executes for 1 unit. Finished.
Round 3

- P1 executes for 1 unit. Finished.

What if the Time Quantum changes?
This is an important interview concept.

Time Quantum	Effect

Very small	More context switching overhead

Very large	Behaves more like FCFS

Balanced	Better response and fairness
Advantages:
- Fair CPU allocation.
- Suitable for interactive, time-sharing systems.
- No single ready process can continuously monopolise the CPU.
Disadvantages:
- Too many context switches if quantum is too small.
- Poor response behaviour if quantum is too large.

Priority Scheduling
Algorithm 4
In Priority Scheduling, each process is assigned a priority.

The CPU executes the process with the highest priority first.

For example:
Process	Burst Time	Priority
P1	5	3
P2	3	1
P3	2	2
Assume smaller priority number means higher priority.

Execution order:
1. P2 (Priority 1)
2. P3 (Priority 2)
3. P1 (Priority 3)
Priority Scheduling Gantt Chart
P2

P3

P1


0

3

5

10


What is Starvation?
This is an important concept associated with Priority Scheduling.

Starvation occurs when a process waits for a very long time because other higher-priority processes keep getting the CPU.

Example:

Suppose P1 has priority 5.

But whenever P1 is about to execute, a new process with priority 1 arrives.

P1 keeps waiting.

This problem is called starvation.
Solution: Aging
Aging is a technique used to prevent starvation.

The operating system gradually increases the priority of a process that has been waiting for a long time.

Eventually, that process gets an opportunity to execute.

Remember:
- Priority scheduling decides execution based on priority.
- Starvation means indefinite or excessively long waiting.
- Aging helps prevent starvation.
6. Three important scheduling calculations
Now comes the numerical portion.

You must understand these three terms because they are used in scheduling problems and interviews.
A. Completion Time (CT)
The time at which a process finishes execution.
B. Turnaround Time (TAT)
Total time taken by a process from arrival until completion.

Formula:

TAT = CT - AT


C. Waiting Time (WT)
Total time a process spends waiting in the ready queue.

Formula:
WT = TAT - BT

D. Response Time (RT)
Time between process arrival and its first CPU execution.
RT = First Start Time - AT


Let's calculate everything using our FCFS example.
Process	AT	BT
P1	0	5
P2	0	3
P3	0	1
Gantt chart:

0 — P1 — 5 — P2 — 8 — P3 — 9
Calculation for P1
- CT = 5
- AT = 0
- BT = 5

TAT=5-0=5

WT=5-5=0

RT=0-0=0


Calculation for P2
- CT = 8
- AT = 0
- BT = 3

TAT=8-0=8

WT=8-3=5

RT=5-0=5


Calculation for P3
- CT = 9
- AT = 0
- BT = 1
\[
TAT=9-0=9
\]

\[
WT=9-1=8
\]

\[
RT=8-0=8
\]


Final calculation table
Process	CT	TAT	WT	RT
P1	5	5	0	0
P2	8	8	5	5
P3	9	9	8	8
Average Waiting Time:

AWT={0+5+8}/ {3}
boxed{AWT=4.33}


Average Turnaround Time:

ATAT={5+8+9}/{3}
boxed{ATAT=7.33}

One important difference:

Waiting Time counts all waiting periods, whereas Response Time only counts the wait until the process first gets CPU time.

For non-preemptive FCFS, they happen to be equal in this example. In Round Robin, they can be different.