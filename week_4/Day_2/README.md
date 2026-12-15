# Week 4, Day 2: CPU Scheduling

This lesson introduces CPU scheduling and explains the examples in
[`theory_cpu_shedule.md`](./theory_cpu_shedule.md) and the runnable
Round Robin simulation in [`schedule_rr.py`](./schedule_rr.py).

It is written for beginners: start with the terms and diagrams, then follow
the Round Robin example through the queue, code, output, and calculations.

## What you will learn

By the end, you should be able to:

- Explain why an operating system needs a CPU scheduler.
- Read arrival time, burst time, time quantum, and process priority.
- Compare FCFS, SJF, Round Robin, and Priority Scheduling.
- Read a Gantt chart and use it to find a process's completion time.
- Explain how the Python program's FIFO ready queue works.
- Calculate turnaround, waiting, and response times for the program's input.
- Identify assumptions and limitations in this small simulation.

## Files in this lesson

| File | Purpose |
|---|---|
| `README.md` | Beginner-friendly lesson, worked examples, Gantt charts, and code walkthrough. |
| `theory_cpu_shedule.md` | Original study notes covering scheduling algorithms and calculations. |
| `schedule_rr.py` | Runnable Round Robin example using three processes and a time quantum of 2. |

## 1. Why CPU scheduling is needed

A process is a running program. Many processes may be ready to run, but a
single CPU core can execute only one process at a time. The operating system's
scheduler chooses which ready process gets the CPU next.

```text
New or waiting work
        |
        v
  +-------------+       choose next process       +-----+
  | Ready queue | ------------------------------> | CPU |
  +-------------+                                 +-----+
        ^                                             |
        | process still has work                     | process finishes
        +---------------------------------------------+----> Completed
```

In the Python example, all processes are already ready at time 0. The ready
queue decides the order in which they receive CPU time.

## 2. Important terms

| Term | Meaning | Example |
|---|---|---|
| Process | A program that is currently running or waiting to run. | `P1`, `P2`, or `P3` |
| Arrival Time (AT) | The time a process enters the ready queue. | `AT = 0` means ready from the beginning. |
| Burst Time (BT) | Total CPU time a process needs to finish. | `P1` needs 5 time units in the script. |
| Remaining Time | CPU work a process still needs after its previous turns. | If `P1` needs 5 and has run for 2, 3 remain. |
| Ready Queue | Processes waiting for their next CPU turn. | The script uses a FIFO `deque`. |
| Time Quantum | Maximum CPU time allowed in one Round Robin turn. | The script uses `2` time units. |
| Completion Time (CT) | The clock time when a process finishes. | `P2` completes at time 9 in the script. |
| Turnaround Time (TAT) | Total time from arrival to completion: `CT - AT`. | Includes both execution and waiting. |
| Waiting Time (WT) | Time spent waiting in the ready queue: `TAT - BT`. | Does not include time executing on the CPU. |
| Response Time (RT) | Time until the process first gets CPU: `first start - AT`. | May be shorter than total waiting time. |
| Preemption | Pausing a process before it finishes so another can run. | Round Robin preempts after a quantum when work remains. |
| Context switch | The CPU changes from one process to another. | Real systems have some switching cost. |

The examples use abstract time units. They are not seconds or milliseconds
unless a real system explicitly defines them that way.

## 3. Scheduling algorithms in the theory notes

The following charts use the process values shown in the lesson notes. In each
chart, the numbers on the bottom are clock-time boundaries. A process occupies
the interval between two adjacent boundaries. The chart bars are proportional
to the interval lengths.

### 3.1 First Come, First Served (FCFS)

FCFS runs processes in the order they enter the queue. For this example, all
processes arrive at time 0, so their listed order is used.

| Process | Arrival time | Burst time |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 0 | 3 |
| P3 | 0 | 1 |

```text
0                   5           8   9
|         P1        |     P2    | P3|
```

- `P1` runs from 0 to 5.
- `P2` runs from 5 to 8.
- `P3` runs from 8 to 9.

FCFS is straightforward, but a short task can wait behind a long task. This
can create the **convoy effect**, where several short tasks are delayed by one
long task at the front of the queue.

### 3.2 Shortest Job First (SJF)

Non-preemptive SJF chooses the ready process with the smallest burst time.
Using the same burst times, the order is `P3`, `P2`, then `P1`.

| Process | Burst time |
|---|---:|
| P1 | 5 |
| P2 | 3 |
| P3 | 1 |

```text
0   1           4                   9
| P3|     P2    |         P1        |
```

- `P3` runs from 0 to 1.
- `P2` runs from 1 to 4.
- `P1` runs from 4 to 9.

SJF can reduce average waiting time when all jobs are available and their
burst times are known. A long process can be delayed by shorter jobs. In the
preemptive version, Shortest Remaining Time First (SRTF), a newly ready job
with less remaining work can interrupt the running job.

### 3.3 Round Robin (RR)

Round Robin gives each ready process up to one time quantum. If it is not
finished, it goes to the back of the queue. For this notes example, the
processes have burst times `P1 = 5`, `P2 = 3`, and `P3 = 1`, with a quantum of
2. They all arrive at time 0.

```text
0       2       4   5       7   8   9
|   P1  |   P2  | P3|   P1  | P2| P1|
```

The turns are:

1. `P1`: 0-2; 3 units remain.
2. `P2`: 2-4; 1 unit remains.
3. `P3`: 4-5; complete.
4. `P1`: 5-7; 1 unit remains.
5. `P2`: 7-8; complete.
6. `P1`: 8-9; complete.

Round Robin is useful for sharing CPU time among interactive tasks. A very
small quantum creates more turns and context switches. A very large quantum
makes the algorithm behave more like FCFS.

### 3.4 Priority Scheduling

Priority Scheduling chooses a process based on its priority. The notes'
example uses a smaller number to mean a higher priority and assumes all
processes arrive at time 0. The chart below is non-preemptive: once a process
starts, it runs until completion.

| Process | Burst time | Priority |
|---|---:|---:|
| P1 | 5 | 3 |
| P2 | 3 | 1 |
| P3 | 2 | 2 |

```text
0           3       5                   10
|     P2    |   P3  |         P1        |
```

The order is `P2`, `P3`, `P1`, because their priorities are 1, 2, and 3.
Priority rules differ between systems, so always check whether a smaller or
larger number means higher priority.

**Starvation** can occur if a low-priority process keeps waiting while
higher-priority work arrives. **Aging** can reduce starvation by gradually
improving the priority of processes that have waited a long time.

## 4. The Python Round Robin example

The runnable script uses:

| Process | Burst time |
|---|---:|
| P1 | 5 |
| P2 | 3 |
| P3 | 8 |

The quantum is 2. All three are added to the ready queue immediately, in the
order `P1`, `P2`, `P3`. The chart below matches the script's actual output.

```text
0       2       4       6       8   9       11  12      14      16
|   P1  |   P2  |   P3  |   P1  | P2|   P3  | P1|   P3  |   P3  |
```

### Turn-by-turn trace

| Turn | Process | Start | End | CPU used | Remaining after turn | Result |
|---:|---|---:|---:|---:|---:|---|
| 1 | P1 | 0 | 2 | 2 | 3 | Requeued |
| 2 | P2 | 2 | 4 | 2 | 1 | Requeued |
| 3 | P3 | 4 | 6 | 2 | 6 | Requeued |
| 4 | P1 | 6 | 8 | 2 | 1 | Requeued |
| 5 | P2 | 8 | 9 | 1 | 0 | Finished |
| 6 | P3 | 9 | 11 | 2 | 4 | Requeued |
| 7 | P1 | 11 | 12 | 1 | 0 | Finished |
| 8 | P3 | 12 | 14 | 2 | 2 | Requeued |
| 9 | P3 | 14 | 16 | 2 | 0 | Finished |

`P3` appears in two consecutive final slices. After the 12-14 slice, `P3`
still has 2 units left, so the program puts it back into the queue. It is the
only process left, so it is selected again immediately.

## 5. How `schedule_rr.py` works

### Import and input data

```python
from collections import deque

processes = {
    "P1": 5,
    "P2": 3,
    "P3": 8,
}

time_qunatum = 2
```

- `deque` is a double-ended queue. Its `popleft()` operation removes the
  process at the front, and `append()` places unfinished work at the back.
- `processes` maps each process name to its total CPU burst time.
- `time_qunatum` is the script's variable name for the time quantum. The name
  is misspelled in the source, but its value and use are the intended quantum.
- No arrival times are stored. The program treats every process as ready at
  time 0.

### Queue and remaining-time setup

```python
ready_queue = deque(processes.keys())
remaining_time = processes.copy()
current_time = 0
```

- `ready_queue` starts as `P1`, `P2`, `P3`, preserving dictionary insertion
  order.
- `remaining_time` is a separate copy. Updating it does not change the
  original burst-time inputs.
- `current_time` is the simulated CPU clock.

### One scheduling turn

```python
process = ready_queue.popleft()
execution_time = min(time_qunatum, remaining_time[process])

start_time = current_time
current_time += execution_time
remaining_time[process] -= execution_time
```

1. Remove the next process from the front of the ready queue.
2. Run it for the smaller of the quantum and the work it still needs. This
   prevents the program from running a process longer than its remaining
   burst.
3. Save the start time, advance the clock, and subtract the CPU time used.
4. Print the start and end times for this slice.

### Requeue or finish

```python
if remaining_time[process] > 0:
    ready_queue.append(process)
```

If work remains, the process goes to the back of the queue for another turn.
If no work remains, it is not added back and is therefore finished. The
`while ready_queue` loop continues until every process has completed.

### Pseudocode

```text
put each process in the ready queue
copy each process's burst into its remaining-time value
set the simulated clock to zero

while the ready queue is not empty:
    take the front process
    run it for min(quantum, remaining time)
    advance the clock and reduce its remaining time
    if work remains:
        put the process at the back of the queue
```

## 6. Run the program

From the repository root, run:

```bash
python3 "week_4/Day_2/schedule_rr.py"
```

The quotes are safe to keep when entering a file path in a shell.

### Expected output

```text
Round_robin Scheduling
----------------------------
Process P1 executed from 0 to 2
Process P2 executed from 2 to 4
Process P3 executed from 4 to 6
Process P1 executed from 6 to 8
Process P2 executed from 8 to 9
Process P3 executed from 9 to 11
Process P1 executed from 11 to 12
Process P3 executed from 12 to 14
Process P3 executed from 14 to 16
----------------------------
All processes completed.
```

The output is deterministic for the current inputs because all processes are
present at the start and the queue order is fixed. Changing the burst times,
quantum, or insertion order changes the trace and Gantt chart.

## 7. Scheduling calculations for the script

The program prints execution slices but does not calculate scheduling
statistics. Since all arrival times are assumed to be 0:

- `CT` is the final end time for each process.
- `TAT = CT - AT`
- `WT = TAT - BT`
- `RT = first start time - AT`

| Process | AT | BT | First start | CT | TAT | WT | RT |
|---|---:|---:|---:|---:|---:|---:|---:|
| P1 | 0 | 5 | 0 | 12 | 12 | 7 | 0 |
| P2 | 0 | 3 | 2 | 9 | 9 | 6 | 2 |
| P3 | 0 | 8 | 4 | 16 | 16 | 8 | 4 |

For example, `P1` completes at 12. Its turnaround time is `12 - 0 = 12`;
its waiting time is `12 - 5 = 7`; its response time is `0 - 0 = 0`.

```text
Average waiting time    = (7 + 6 + 8) / 3  = 7
Average turnaround time = (12 + 9 + 16) / 3 = 12.33
Average response time   = (0 + 2 + 4) / 3  = 2
```

Waiting time and response time are different. Response time counts only the
wait before the first CPU turn; waiting time includes every wait between
turns as well.

## 8. What this simulation does not model

This is a small teaching example, not a complete operating-system scheduler.
It:

- Assumes every process arrives at time 0.
- Uses the same fixed quantum for every process.
- Does not model I/O, blocking, priorities, or process creation.
- Does not add time for context switches.
- Does not model multiple CPU cores or run processes in parallel.
- Does not calculate completion, waiting, turnaround, or response times in
  the program; those values above are derived from its output.

On a real system, process arrivals and other events can change the ready queue
while scheduling is in progress.

## 9. Common questions and mistakes

### Why use `min(quantum, remaining_time)`?

The process may need less time than a full quantum. For example, `P2` needs
only 1 unit in its second turn, so it runs from 8 to 9 instead of 8 to 10.

### Why put an unfinished process at the back?

This gives other ready processes a chance to run before that process gets
another turn. It is the central queue rule of Round Robin.

### Does a quantum mean that every slice has exactly that length?

No. A slice is at most the quantum. It is shorter when that process has less
remaining work.

### Why are there multiple Gantt blocks for one process?

A preempted process can return to the queue and run later. Its total burst
time is the sum of all its slices. For `P1` in the script, `2 + 2 + 1 = 5`.

### Is Round Robin the same as running tasks in parallel?

No. This simulation advances one CPU timeline, one process at a time. The
processes share CPU time by taking turns; the program does not create operating
system processes or threads.

## 10. Practice

1. If the quantum changes from 2 to 3, which process runs first and how much
   work remains after its first turn?
2. Why does `P3` finish in two consecutive slices at the end of this run?
3. What is `P2`'s response time, and why is it not the same as its waiting
   time?
4. If `P1` is inserted after `P3` in the initial dictionary, what part of the
   execution trace will change?
5. Which scheduling algorithm from the notes can cause the convoy effect?
6. How might aging help with starvation in Priority Scheduling?

## Quick recap

- The ready queue contains processes waiting for CPU time.
- Round Robin takes the queue's first process, runs it for at most one
  quantum, and requeues it if work remains.
- The script uses `deque` for FIFO queue operations and a separate mapping
  for remaining burst times.
- A Gantt chart shows which process ran during each interval.
- The displayed timings are simulated time units, not measured wall-clock
  execution time.
