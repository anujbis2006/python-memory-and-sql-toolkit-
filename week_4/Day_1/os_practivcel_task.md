# OS Process-Monitoring Practical Task

This exercise uses common macOS/Linux terminal tools to inspect processes.
The exact output depends on your computer and changes while programs start
and stop.

## 1. List running processes

```bash
ps aux
```

`ps` means “process status.” The `aux` options request a broad list of
processes, including processes not attached to the current terminal.

Useful columns include:

| Column | Meaning |
|---|---|
| `USER` | Account running the process |
| `PID` | Process ID assigned by the operating system |
| `%CPU` | Recent CPU usage for that process |
| `%MEM` | Approximate share of physical memory used |
| `STAT` | Process state/status code |
| `COMMAND` | Program or command associated with the process |

PIDs and resource percentages are live values. Do not expect your output to
match another computer.

## 2. Find Python processes

```bash
ps aux | grep '[p]ython'
```

The pipe (`|`) sends the output of `ps aux` to `grep`, which filters for lines
containing `python`. The bracket pattern helps avoid matching the `grep`
command itself.

You can also inspect one process by replacing `<PID>` with a PID from your
own output:

```bash
ps -p 12345 -o pid,ppid,%cpu,%mem,stat,command
```

Replace `12345` with a PID from your own output. `PPID` is the parent process
ID; this can help show which process started another process.

## 3. Watch resource use

```bash
top
```

`top` refreshes a live view of processes and system resource usage. Press
`q` to quit. Its display and available options vary across operating systems.

## 4. Connect a Python process to its PID

Python can print its current process ID:

```python
import os

print("My process ID:", os.getpid())
```

Run a Python program, note the PID it prints, and look for that PID in the
process-monitoring output.

## Questions to answer

1. What PID did your Python program print?
2. Which command column shows the program being run?
3. What changes in `top` while a program is using CPU?
4. Can two processes have the same PID at the same time on one system?
5. Why can a process disappear from `ps` between two checks?

## Privacy and safety

Process listings can contain account names, command-line arguments, file
paths, and details about currently running applications. Avoid publishing
raw `ps` or `top` output. Share only a small, redacted excerpt when it is
necessary for a technical question.

Do not terminate a process just because you do not recognize it. Identify
what it belongs to and make sure it is safe to stop first.
