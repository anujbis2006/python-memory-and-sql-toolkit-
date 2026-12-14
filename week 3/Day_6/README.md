# Week 3 · Day 6 — Threaded TCP Servers and Race Conditions

This lesson builds on the Day 5 socket example. A single-threaded server can
get stuck serving one slow client before it returns to accept another. Here,
the server starts a separate **thread** for each client connection so each
client can be handled independently.

The lesson also shows a different threading concern: multiple threads
accessing the same variable. A `threading.Lock` protects the shared counter
while each thread updates it.

> **Big picture:** The server's main thread accepts connections. A worker
> thread handles each client. If threads share data, use a lock to protect
> updates that must stay consistent.

## What you will learn

- Why a single-threaded connection handler can make other clients wait.
- How a TCP server accepts many connections and assigns each to a thread.
- How a client sends messages and reads server responses.
- How `start()` and `join()` control thread lifecycles.
- What a race condition is and how a lock protects shared state.
- Why thread-per-client is a useful learning pattern but not a complete
  production server.

## Contents

- [Start here](#start-here)
- [The full picture](#the-full-picture)
- [Important terms](#important-terms)
- [Day 6 files](#day-6-files)
- [How to run multiple clients](#how-to-run-multiple-clients)
- [Line-by-line walkthrough](#line-by-line-walkthrough)
- [Race conditions and locks](#race-conditions-and-locks)
- [Troubleshooting](#troubleshooting)
- [Limitations and safety notes](#limitations-and-safety-notes)
- [Practice and self-check](#practice-and-self-check)
- [Quick reference](#quick-reference)

## Start here

Recommended order:

1. [`problem_from_day_5.py`](./problem_from_day_5.py) — understand the
   single-client bottleneck that this lesson addresses.
2. [`multi_client_server.py`](./multi_client_server.py) — see how a server
   starts one thread per connection.
3. [`client.py`](./client.py) — connect, send messages, read replies, and
   disconnect.
4. [`race_condittion.py`](./race_condittion.py) — protect a shared counter
   with a lock.

The filenames contain spelling errors (`race_condittion.py` and
`problem_from_day_5.py`), so the links and commands below keep the exact
filenames in the folder.

## The full picture

### Multiple clients connected to one server

```mermaid
flowchart TD
    M[Server main thread] --> A[accept client A]
    M --> B[accept client B]
    M --> C[accept client C]
    A --> TA[Worker thread A handles client A]
    B --> TB[Worker thread B handles client B]
    C --> TC[Worker thread C handles client C]
    TA <-->|messages and replies| CA[Client A]
    TB <-->|messages and replies| CB[Client B]
    TC <-->|messages and replies| CC[Client C]
```

The main thread does not handle a client's messages itself. It accepts a
connection, starts a worker thread with that connection, and then goes back
to `accept()` for the next client. Each worker reads and responds to its own
client.

### One message round trip

```mermaid
sequenceDiagram
    participant C as Client
    participant M as Server main thread
    participant W as Client worker thread
    C->>M: TCP connect to 127.0.0.1:5000
    M->>M: accept() returns connection and client address
    M->>W: Start thread with this connection
    C->>W: Send message bytes
    W->>W: Receive and decode message
    W-->>C: Send "Server received: ..." bytes
    C->>C: Receive and display reply
    C->>W: Type exit and close socket
    W->>W: recv() returns b''; close connection
    Note over M,W: Main thread keeps listening for other clients
```

### What “concurrently” means here

Threads allow a client handler waiting for network input to pause while
another handler can make progress. This is useful for I/O-bound work such as
socket communication. It does **not** mean pure-Python CPU calculations
automatically run in parallel across CPU cores in a conventional
GIL-enabled CPython build.

## Important terms

| Term | Simple meaning | In this lesson |
|---|---|---|
| Client | Program that starts a connection | Each run of `client.py` |
| Server | Program that waits for and responds to connections | One run of `multi_client_server.py` |
| Socket | Endpoint used to send and receive network data | TCP sockets in the client and server |
| Main thread | The server thread that accepts incoming connections | Runs `server.accept()` in a loop |
| Worker thread | A separate thread that handles one connection | Runs `handle_client(conn, addr)` |
| Shared state | Data multiple threads can access | The module-level `counter` |
| Race condition | A result depends on the timing/order of concurrent access | Could affect an unprotected shared counter |
| Lock | A synchronization tool that allows one thread into a protected section at a time | `threading.Lock()` around `counter += 1` |
| `join()` | Wait for a thread to finish | Main thread waits for both counter workers |

## Day 6 files

| File | What it contains | What to expect |
|---|---|---|
| [`problem_from_day_5.py`](./problem_from_day_5.py) | Comment-only explanation of why a server occupied with one client can delay others. | Running it prints nothing. |
| [`multi_client_server.py`](./multi_client_server.py) | A TCP listener that creates a thread for every accepted client. | Prints connections, messages, replies through clients, and disconnects. Runs until stopped. |
| [`client.py`](./client.py) | An interactive TCP client that sends messages until you type `exit`. | Run one copy per client terminal. |
| [`race_condittion.py`](./race_condittion.py) | Two threads safely increment one shared counter using a lock. | Prints `200000` after both threads finish. |

## How to run multiple clients

All commands below are run from the **repository root**. Use one terminal
window for the server and one separate terminal window for each client.
These scripts use Python's standard library; no packages need to be installed.

### 1. Start one server

In Terminal 1:

```bash
python3 "week 3/Day_6/multi_client_server.py"
```

The server prints:

```text
Server started...
```

Leave this terminal open. The server is now listening and waiting in
`accept()`. Waiting here is normal.

### 2. Start the first client

In Terminal 2:

```bash
python3 "week 3/Day_6/client.py"
```

Type a message and press Enter:

```text
Connected to server!
Enter message: hello from client one
Server received: hello from client one
Enter message:
```

### 3. Start another client while the first remains connected

In Terminal 3, run the **same client command**:

```bash
python3 "week 3/Day_6/client.py"
```

Now both client terminals can send messages to the same server. The server
terminal displays output similar to:

```text
Server started...
Connected: ('127.0.0.1', 63001)
('127.0.0.1', 63001): hello from client one
Connected: ('127.0.0.1', 63002)
('127.0.0.1', 63002): hello from client two
```

The client port numbers will differ each run. Each client types `exit` to
close **its own** connection. The server keeps running so other clients can
connect. Press **Ctrl+C** in the server terminal when you want to stop the
server.

> **Key point:** Start the server once. Start each client in its own terminal.
> If you try to start a client before the server, the connection will be
> refused because nothing is listening yet.

## Line-by-line walkthrough

### `multi_client_server.py`: create the listening socket

```python
import socket
import threading
```

- `socket` provides TCP networking.
- `threading` provides threads, which let the server handle different
  connections with separate flows of execution.

```python
def handle_client(conn, addr):
```

This function handles **one connected client**.

- `conn` is the connected socket returned by `accept()`. Use it for this
  client's messages and replies.
- `addr` is the client's network address, useful for identifying log
  messages.

```python
    print(f"Connected: {addr}")
```

Print the client address when its handler begins. Because several threads can
print, messages from different clients can interleave.

```python
    try:
        while True:
            data = conn.recv(1024)
```

- The loop keeps serving this client until it disconnects or an error occurs.
- `recv(1024)` waits for up to 1024 bytes from this particular connection.
  Network data is bytes, not Python text.
- Since `recv()` waits, one worker thread can be waiting on its client while
  the main server thread accepts another connection.

```python
            if not data:
                break
```

When the peer closes a TCP connection cleanly, `recv()` returns empty bytes
(`b''`). This handler exits its loop for that client.

```python
            message = data.decode()
            print(f"{addr}: {message}")
```

- `decode()` turns received bytes into text.
- The address is printed next to the message so the server operator can see
  which connection sent it.

```python
            response = f"Server received: {message}"
            conn.sendall(response.encode())
```

- The server builds a reply string.
- `encode()` converts the string into bytes.
- `sendall()` sends all the bytes or raises an error. It sends through this
  client's connected socket, not the listening socket.

```python
    except ConnectionError:
        print(f"Connection error: {addr}")
```

If a network connection fails while being handled, log which client had a
connection error.

```python
    finally:
        conn.close()
        print(f"Disconnected: {addr}")
```

The `finally` block runs when the handler exits normally or after a caught
connection error. It closes the client socket and logs the disconnection.
Closing this connection does not close the server's listening socket.

### `multi_client_server.py`: create and configure the listener

```python
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
```

- `AF_INET` selects IPv4.
- `SOCK_STREAM` selects TCP.
- This socket is the **listening socket**. It accepts new connections; it is
  not used to send each client's replies.

```python
server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)
```

Ask the operating system to allow the local address to be reused in common
server-restart situations. This is helpful during development, but it does
not make it safe to run two active servers on the same address and port.

```python
server.bind(("127.0.0.1", 5000))
server.listen()
print("Server started...")
```

- `bind()` reserves `127.0.0.1:5000` for this listener.
- `127.0.0.1` is loopback: this server accepts connections from this same
  computer, not other devices on your network.
- `listen()` tells the operating system this socket is ready for incoming
  TCP connections. The OS maintains a queue for connections waiting to be
  accepted.
- The print is a message for you; it does not itself accept connections.

```python
while True:
    conn, addr = server.accept()
```

This is the server's main loop. `accept()` blocks while waiting for the next
connection. When a client arrives, it returns:

- `conn`: a new socket dedicated to communicating with that client.
- `addr`: the client's address.

The original `server` listening socket remains available to accept other
clients.

```python
    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )
    thread.start()
```

- `threading.Thread(...)` creates a worker thread configured to call
  `handle_client(conn, addr)`.
- `target` is the function the new thread will run.
- `args` supplies the arguments to that function.
- `start()` begins the thread. It returns control to the main thread, which
  loops back to `accept()` instead of waiting for that client's conversation
  to finish.

That is the core multi-client pattern:

```text
accept a client → start its handler thread → accept the next client
```

### `client.py`: connect, chat, and disconnect

```python
import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
```

Import the networking library and create an IPv4 TCP socket. This socket
belongs to this one client process.

```python
client.connect(("127.0.0.1", 5000))
print("Connected to server!")
```

`connect()` asks the server at the matching address and port to establish a
TCP connection. It will fail if the server is not running or listening at
that address. The success message prints only after connection succeeds.

```python
while True:
    message = input("Enter message: ")
```

Keep asking the person using this client for another message. `input()` waits
for keyboard input in this client terminal; it does not stop the server or
other client terminals.

```python
    if message.lower() == "exit":
        break
```

If the user types `exit` in any letter case, leave the loop. The client does
not send the word `exit` to the server; it uses it as a local command to
close this connection.

```python
    client.sendall(message.encode())
    response = client.recv(1024)
    print(response.decode())
```

For each other input:

1. `encode()` converts the text into bytes.
2. `sendall()` sends those bytes to the server.
3. `recv(1024)` waits for the server's reply.
4. `decode()` converts the response bytes back to text for printing.

The client waits for a reply before asking for its next message. This simple
request/reply behavior keeps the example easy to follow.

```python
client.close()
```

Close this client's socket after the user types `exit`. The server's handler
then sees the disconnect when `recv()` returns empty bytes and closes its
own connected socket.

### `problem_from_day_5.py`: the bottleneck explained

This file contains comments only, so running it prints nothing. It describes
the single-threaded version of a server:

```text
accept client A → handle A until done → accept client B
```

If the server does all the client communication in its main thread, a slow
client can delay acceptance or handling of later clients. The Day 6 threaded
server instead uses:

```text
accept client A → start handler A
accept client B → start handler B
```

The main thread can keep accepting new connections while worker threads
handle existing clients.

## Race conditions and locks

### The shared counter

In [`race_condittion.py`](./race_condittion.py), both threads call the same
`increment()` function and update the same module-level variable:

```python
counter = 0
lock = threading.Lock()
```

- `counter` is shared by threads in this Python process.
- `threading.Lock()` creates a lock that protects a critical section.

```python
def increment():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1
```

- `global counter` tells Python that assignments in this function update the
  module-level `counter`, rather than creating a local variable.
- The loop repeats 100,000 times for each thread.
- `with lock:` acquires the lock before entering its body and releases it
  when the body exits, including if an exception occurs.
- `counter += 1` is a read-modify-write operation. Both reading and updating
  are protected so two threads cannot perform that update in the critical
  section at the same time.

```python
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print(counter)
```

- Create two threads that both run `increment()`.
- `start()` begins each thread.
- `join()` makes the main thread wait until that worker finishes.
- Only after both `join()` calls is the final total printed.
- Each thread adds 100,000, so the protected final result is `200000`.

### What a race condition would mean

Without synchronization, two updates can interleave conceptually like this:

```text
Thread A reads counter = 0
Thread B reads counter = 0
Thread A writes counter = 1
Thread B writes counter = 1  ← one increment was lost
```

That is a **race condition**: the outcome depends on timing. The exact
incorrect result is not predictable, and a race is not guaranteed to appear
on every run. The file's runnable example uses a lock, so it demonstrates
**preventing** the race and should print the correct total.

### Locks in real applications

Locks can protect shared in-memory state, such as a counter or a small
in-memory structure. Keep the protected section small so other threads do
not wait longer than necessary.

A Python lock does not replace database transactions, database-level
concurrency control, or distributed locks. It only coordinates threads
sharing that lock inside this running process.

## Troubleshooting

| Symptom | Likely explanation | What to do |
|---|---|---|
| Client shows `ConnectionRefusedError` | The server is not running, has stopped, or is using another address or port. | Start `multi_client_server.py` first. Confirm both files use `127.0.0.1` and port `5000`. |
| Server only prints `Server started...` | It is waiting for a client in `accept()`. | This is normal. Run `client.py` in another terminal. |
| The client waits at `Enter message:` | It is waiting for keyboard input. | Type a message and press Enter. |
| A client appears to hang after a message | It is waiting for the server's response in `recv()`. | Check that the server is running and that its handler is still connected. |
| Server reports `Address already in use` | Another process is using port `5000`. | Stop the old server with Ctrl+C, then retry. |
| One client exits and the server exits too | The wrong script may have been started, or the server encountered an uncaught error. | Run `multi_client_server.py` (not a one-client Day 5 server) and inspect the server terminal traceback. |
| Two people are using different computers | `127.0.0.1` points to each person's own computer. | This example is local-only; both clients must run on the server's machine unless networking is deliberately reconfigured. |
| Counter output is not `200000` after changing code | The update may no longer be protected, or the main thread may print before workers finish. | Keep the lock around the update and call `join()` on every worker before printing. |

## Limitations and safety notes

This is a teaching server, not a production-ready public service:

- It creates one new thread for every accepted connection and has no maximum
  client limit. A real server should bound its resources, often with a thread
  pool, async server, or server framework.
- It binds to `127.0.0.1`, which is appropriate for local practice but is not
  reachable from other devices.
- TCP is a byte stream, not a message protocol. `recv(1024)` reads up to
  1024 bytes; larger data or rapid consecutive messages need a framing
  protocol (such as length prefixes or delimiters).
- The example does not add authentication, encryption, or production-grade
  error handling. Do not expose it to an untrusted network as-is.
- Threads help with I/O waits, but they add memory and scheduling overhead.
  For large numbers of clients, consider an async server or a managed worker
  pool.

## Practice and self-check

Try these experiments:

1. Start the server and two client terminals. Keep both clients connected at
   once and send messages from each.
2. Type `exit` in one client. Does the other client remain connected?
3. Change the reply format in `handle_client()`. What do both clients see?
4. In `race_condittion.py`, change both loop counts to 1,000. What should the
   total be?
5. Temporarily remove `with lock:` and run the counter example several
   times. Does the result always differ? Why is timing-dependent behavior
   difficult to test reliably?
6. Why does the server need a separate `conn` for each client instead of
   using the listening socket to send every response?

<details>
<summary><strong>Check your understanding</strong></summary>

- **How many server processes do you start?** One.
- **How do you add more clients?** Start another `client.py` process in
  another terminal.
- **What does the main server thread do after starting a worker?** Returns to
  `accept()` to wait for another client.
- **What does `conn` represent?** The connected socket dedicated to one
  client.
- **What does `join()` do?** Waits for the specified thread to finish.
- **Why use a lock for the counter?** It prevents overlapping updates to
  shared mutable state.
- **Does the lock make a server accessible from other computers?** No. The
  server binds to loopback; network reachability is separate.

</details>

## Quick reference

| Code | Meaning |
|---|---|
| `threading.Thread(target=fn, args=(...))` | Create a worker thread. |
| `thread.start()` | Start the worker. |
| `thread.join()` | Wait for the worker to finish. |
| `server.accept()` | Wait for a new client and return its connected socket and address. |
| `conn.recv(1024)` | Receive up to 1024 bytes from one connection. |
| `conn.sendall(data)` | Send all bytes in `data`, or raise an error. |
| `threading.Lock()` | Create a lock for coordinating shared state. |
| `with lock:` | Acquire the lock for a block, then release it automatically. |
| `conn.close()` | Close one client's connection. |
| `server.close()` | Close the listening socket (not called by this infinite-loop demo). |

## Main ideas to remember

1. Start one server, then start each client in its own terminal.
2. The main thread accepts connections; a worker thread handles each client.
3. Each connection has its own connected socket (`conn`).
4. Use locks when threads update shared mutable state that must remain
   consistent.
5. `join()` waits for workers; it does not start them.
6. Thread-per-client is easy to learn, but unbounded threads are not a
   production scaling strategy.
