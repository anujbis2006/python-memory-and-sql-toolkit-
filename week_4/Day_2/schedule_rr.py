# implementing Round robin
from collections import deque

# process name and burst time
processes = {
    "P1": 5,
    "P2": 3,
    "P3": 8,
}

time_qunatum = 2

# Cretae a queue of processes
ready_queue = deque(processes.keys())

# store remainaing busrt time
remaining_time = processes.copy()
current_time = 0
print("Round_robin Scheduling")
print("----------------------------")

while ready_queue:
    process = ready_queue.popleft()
    # Execute the process for time quantum or remaining time, whichever is smaller
    execution_time = min(time_qunatum, remaining_time[process])

    start_time = current_time
    current_time += execution_time
    remaining_time[process] -= execution_time
    print(f"Process {process} executed from {start_time} to {current_time}")

    # If the proces is not completed , add it back to queue
    if remaining_time[process] > 0:
        ready_queue.append(process)

print("----------------------------")
print("All processes completed.")

# OUTPUT:
# Round_robin Scheduling
# ----------------------------
# Process P1 executed from 0 to 2
# Process P2 executed from 2 to 4
# Process P3 executed from 4 to 6
# Process P1 executed from 6 to 8
# Process P2 executed from 8 to 9
# Process P3 executed from 9 to 11
# Process P1 executed from 11 to 12
# Process P3 executed from 12 to 14
# Process P3 executed from 14 to 16
# ----------------------------
# All processes completed.