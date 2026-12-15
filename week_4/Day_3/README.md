# Week 4, Day 3: Handling Operating-System Signals in Python

This guide explains [`signals_demo.py`](./signals_demo.py), a small Python
program that registers handlers for `SIGINT` and `SIGTERM`. It shows how a
running process can receive a signal, respond with a message, and exit through
its own handler instead of stopping immediately.

## Day 3 files

| File | What it demonstrates |
|---|---|
| [`signals_demo.py`](./signals_demo.py) | Handles `SIGINT` and `SIGTERM`; this is the program explained in detail below. |
| [`2. ipc_demo.py`](./2.%20ipc_demo.py) | Uses `multiprocessing.Pipe` for a parent-child message and reply. Its Shared Memory section is conceptual notes; the code does not create shared memory. |
| [`deadlock_demo.py`](./deadlock_demo.py) | Explains deadlock and runs two threads that acquire locks in the same order, avoiding circular wait. |

## What you will learn

- What a signal is and how a process receives one.
- The difference between `SIGINT` and `SIGTERM`.
- How Python registers and calls a signal handler.
- What `signum` and `frame` mean in the handler function.
- How to test the demo with Ctrl+C and with `kill -TERM`.
- What the example does, and what it does not do, when it says it is cleaning
  up.

## 1. What is a signal?

A signal is a notification sent to a process to report an event or request an
action. The operating system or another process can send a signal. A program
can register a handler for some signals so it can respond in a controlled way.

For example:

1. The user presses Ctrl+C while a program is in the foreground.
2. The terminal sends `SIGINT` to the foreground process.
3. Python calls the registered handler.
4. The handler prints a message and exits the program.

The program in this lesson handles two signals:

| Signal | Common source | Meaning in this example |
|---|---|---|
| `SIGINT` | Ctrl+C in the terminal | Ask the running program to stop. |
| `SIGTERM` | `kill -TERM <PID>` | Request that a process terminate gracefully. |

`SIGINT` and `SIGTERM` are requests the program can handle. They are not the
same as `SIGKILL`, which the operating system uses to stop a process
immediately. A process cannot catch or handle `SIGKILL`.

Signal numbers are platform-dependent. On macOS and many Unix-like systems,
`SIGINT` is 2 and `SIGTERM` is 15. The script prints the number it receives,
not the signal's name.

## 2. Signal-handling diagram

The diagram follows the normal run and shows what happens when either
registered signal arrives:

```mermaid
flowchart TD
    A[Start Python process] --> B[Import signal, time, and sys]
    B --> C[Define handle_signal]
    C --> D[Register handler for SIGINT]
    D --> E[Register handler for SIGTERM]
    E --> F[Print startup messages]
    F --> G[Print Working...]
    G --> H[Sleep for 2 seconds]
    H --> I{Signal received?}
    I -->|No| G
    I -->|SIGINT or SIGTERM| J[Call handle_signal signum, frame]
    J --> K[Print received signal number]
    K --> L[Print cleanup message]
    L --> M[sys.exit 0]
    I -->|SIGKILL| N[Operating system stops process]
```

In short:

```text
Ctrl+C -------------------> SIGINT ----+
                                       |
another terminal --SIGTERM------------+--> Python handler --> exit
                                       |
SIGKILL ------------------------------+--> OS stops process directly
```

The final path is different: `SIGKILL` cannot be handled by this Python
function, so the handler's messages and cleanup logic will not run.

## 3. Read the program from top to bottom

### Imports

```python
import signal
import time
import sys
```

| Module | Use in this program |
|---|---|
| `signal` | Provides signal constants and `signal.signal()` for registering handlers. |
| `time` | Provides `time.sleep(2)` to pause between work messages. |
| `sys` | Provides `sys.exit(0)` to end the program from the handler. |

### The handler function

```python
def handle_signal(signum, frame):
    print("\nSignal received:", signum)
    print("Cleaning up before exit...")
    sys.exit(0)
```

Python calls this function after receiving a signal for which it has been
registered.

- `signum` is the signal number. For example, on macOS `SIGINT` is commonly
  2 and `SIGTERM` is commonly 15.
- `frame` is the current Python stack frame when the handler runs. This demo
  does not need it, but Python supplies it to signal handlers.
- The first `print` shows which signal arrived.
- The second `print` demonstrates where a program might report cleanup.
- `sys.exit(0)` requests a normal exit with status code 0.

The message says "Cleaning up", but the example does not actually close any
files, sockets, or other resources. A real program should call its actual
cleanup code or use `try`/`finally` and context managers to manage resources.

### Registering the handlers

```python
signal.signal(signal.SIGINT, handle_signal)
signal.signal(signal.SIGTERM, handle_signal)
```

Each call connects one signal to the handler. After registration:

- Ctrl+C normally causes Python to call `handle_signal` with `SIGINT`.
- A `SIGTERM` sent to this process causes Python to call the same handler
  with `SIGTERM`.

Both signals use the same function here, but the `signum` argument lets the
function tell them apart. Registration must happen in Python's main thread;
this simple script runs entirely in that thread.

### Startup messages and the work loop

```python
print("Program is running.")
print("Press Ctrl+C to stop.")

while True:
    print("Working...")
    time.sleep(2)
```

The loop repeats until a handled signal calls `sys.exit(0)`. Each iteration
prints `Working...`, then pauses for two seconds. The delay makes the
program's activity visible and gives you time to send a signal.

The script continues running after the first work message. This is important:
if it ended immediately, there would be no running process left to handle
Ctrl+C or `SIGTERM`.

## 4. Run and test the demo

Run this command from the repository root:

```bash
python3 "week_4/Day_3/signals_demo.py"
```

The startup output appears, followed by `Working...` about every two seconds:

```text
Program is running.
Press Ctrl+C to stop.
Working...
Working...
Working...
```

The number of `Working...` lines depends on how long you let it run.

### Test `SIGINT` with Ctrl+C

1. Start the script in a terminal.
2. Wait until you see `Working...`.
3. Press **Ctrl+C** in that same terminal.

On macOS, the output will look similar to:

```text
Program is running.
Press Ctrl+C to stop.
Working...
^C
Signal received: 2
Cleaning up before exit...
```

The `^C` terminal marker may look different depending on the terminal. The
important part is that the handler reports the signal and the program exits.

### Test `SIGTERM` from a second terminal

Leave the demo running in Terminal 1. In Terminal 2, find its process ID:

```bash
ps -ax -o pid,command | grep '[s]ignals_demo.py'
```

Check that the command shown belongs to this demo, then replace `12345` with
its PID in the following command:

```bash
kill -TERM 12345
```

Terminal 1 should then display a message similar to:

```text
Signal received: 15
Cleaning up before exit...
```

Use the PID for the demo only. A process ID identifies a particular running
process; do not send a signal to a process you have not identified.

## 5. What the code demonstrates and what it does not

This is a teaching example. It demonstrates:

- A process can register handlers for selected signals.
- A signal can arrive while a program is doing other work or sleeping.
- The handler receives the signal number and can choose how to respond.
- The program can print a message and exit with a chosen status.

It does **not**:

- Perform real resource cleanup; the cleanup line is only an example message.
- Handle `SIGKILL`; no program can install a handler for it.
- Guarantee that every signal will be delivered at an exact point in the
  loop.
- Demonstrate a multi-threaded program or a production shutdown strategy.

Python runs Python-level signal handlers in the main thread. Keep handlers
short and predictable. For more involved cleanup, set a shutdown flag or
organize the program so its normal control flow can release resources safely.

## 6. Common questions

### Why does Ctrl+C trigger the handler?

In a terminal, Ctrl+C normally asks the terminal to send `SIGINT` to the
foreground process group. This script registered `handle_signal` for
`SIGINT`, so Python calls that function.

### Is `SIGTERM` the same as `SIGKILL`?

No. `SIGTERM` is a catchable request to terminate, so this program can run its
handler. `SIGKILL` cannot be intercepted; the operating system stops the
process without running this handler.

### Does this handler really clean up resources?

No. It prints a message and exits. The message shows where cleanup could
happen. Real cleanup would close or release the resources the program owns.

### Why does the handler take two parameters?

Python signal handlers receive the signal number and the current frame. The
program uses `signum` to print the signal received and leaves `frame` unused.

### Why is the loop infinite?

The program must stay alive to demonstrate that it can receive a signal. The
handler provides the controlled exit path when you send `SIGINT` or `SIGTERM`.

## Quick recap

```text
Register handler -> keep process running -> receive signal
                 -> run handler -> report / clean up -> exit
```

- Ctrl+C normally sends `SIGINT`.
- `kill -TERM <PID>` sends a graceful termination request.
- `SIGKILL` cannot be caught or handled.
- This demo prints a cleanup message but does not release real resources.
