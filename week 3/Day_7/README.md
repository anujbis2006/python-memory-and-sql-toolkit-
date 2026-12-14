# Week 3 · Day 7 — Reliable Socket Communication and Managed Concurrency

This lesson takes the threaded socket server from Day 6 and makes its
communication more deliberate. It introduces timeouts, message boundaries,
limited thread pools, graceful connection cleanup, and a small server/client
project that combines these ideas.

The examples use Python's standard library. The mini-project runs on
`127.0.0.1` (your own computer), so it does not need internet access or
third-party packages.

> **The main idea:** TCP carries a stream of bytes. Your program must decide
> how messages end, how long it waits, and how many connections it can handle
> at once.

## What you will learn

- Why `recv()` does not necessarily return one complete message.
- How newline delimiters and length prefixes frame messages.
- How socket timeouts stop operations from waiting forever.
- How a `ThreadPoolExecutor` limits the number of worker threads.
- How `try`/`except`/`finally` and context managers clean up connections.
- How the Day 7 mini-project combines a thread pool, timeouts, and
  newline-framed messages.
- When to use threads and when to consider `asyncio`.

## Contents

- [Start here](#start-here)
- [Day 7 files](#day-7-files)
- [Networking ideas in simple terms](#networking-ideas-in-simple-terms)
- [Message framing](#message-framing)
- [Socket timeouts](#socket-timeouts)
- [Thread pools and cleanup](#thread-pools-and-cleanup)
- [Threading and asyncio](#threading-and-asyncio)
- [Run the examples](#run-the-examples)
- [Mini-project walkthrough](#mini-project-walkthrough)
- [Troubleshooting](#troubleshooting)
- [Limitations and safety notes](#limitations-and-safety-notes)
- [Practice and self-check](#practice-and-self-check)
- [Quick reference](#quick-reference)

## Start here

Read the concepts and run the examples in this order:

1. [`problem_in_day_6.py`](./problem_in_day_6.py) — why unlimited
   thread-per-connection handling can use too many resources.
2. [`TCP_msg_framming.py`](./TCP_msg_framming.py) — how a stream protocol
   tells the receiver where each message ends.
3. [`socket_timeout.py`](./socket_timeout.py) — how to stop waiting forever
   for a socket operation.
4. [`thread_pool_executor.py`](./thread_pool_executor.py) — how a fixed-size
   pool reuses a limited number of threads.
5. [`asynico_and_threading.py`](./asynico_and_threading.py) — compare
   threading with `asyncio` for I/O-oriented work.
6. [`mini_project/server.py`](./mini_project/server.py) and
   [`mini_project/client.py`](./mini_project/client.py) — run the complete
   newline-framed client/server project.

There are spelling mistakes in some existing filenames (`framming` and
`asynico`). The links and commands here use the exact names stored in the
folder.

## Day 7 files

| File | What it teaches | What happens when run |
|---|---|---|
| [`problem_in_day_6.py`](./problem_in_day_6.py) | Why creating an unlimited new thread per client can become expensive. | Notes only; no output. |
| [`TCP_msg_framming.py`](./TCP_msg_framming.py) | TCP stream behavior and a four-byte length-prefix message format. | Sends and receives two framed messages through a local stream socket pair. |
| [`socket_timeout.py`](./socket_timeout.py) | Put a five-second timeout on connect/read operations. | With a listening server that accepts but does not reply, prints `Operation timed out`. |
| [`thread_pool_executor.py`](./thread_pool_executor.py) | Limit task concurrency and clean up resources. | Runs ten sleeping tasks with at most three worker threads; also defines a cleanup example. |
| [`asynico_and_threading.py`](./asynico_and_threading.py) | Compare threads and `asyncio` for I/O waits. | Runs three asynchronous tasks together; it does not start threads. |
| [`mini_project/text.txt`](./mini_project/text.txt) | Lists mini-project features. | Reference notes. |
| [`mini_project/server.py`](./mini_project/server.py) | Accept multiple clients using a five-worker thread pool and newline-framed messages. | Prints connections, received messages, timeouts, and shutdown output. |
| [`mini_project/client.py`](./mini_project/client.py) | Interactive client with a ten-second socket timeout and framed messages. | Sends messages until the user types `exit`. Its comments contain the four-terminal sample transcript. |

## Networking ideas in simple terms

### A TCP connection carries bytes, not messages

TCP is a reliable, ordered **byte stream**. It does not preserve the number or
size of calls to `send()`:

```text
Sender calls:     send("HELLO")     send("WORLD")

Receiver could read: "HELLOWORLD"
                 or: "HEL" then "LOWORLD"
                 or: other byte groupings
```

The network stack decides how bytes are grouped when they arrive. Therefore,
an application protocol needs a rule that tells the receiver where one
message ends.

### Two common framing rules

| Framing approach | How the receiver recognizes the end | Example |
|---|---|---|
| Delimiter-based | Read until a special marker appears. | `Hello\n` |
| Length-prefixed | Read a fixed-size header, then exactly the number of payload bytes stated in that header. | Four-byte length `13`, then 13 payload bytes |

The mini-project uses newline-delimited messages. `TCP_msg_framming.py` shows
a four-byte unsigned length prefix. Both are framing approaches; they are
different protocols and the sender and receiver must agree on which one is
being used.

### Connection and message flow

```mermaid
sequenceDiagram
    participant C as Client
    participant L as Listening server socket
    participant P as Thread pool
    participant H as Client handler
    C->>L: Connect to 127.0.0.1:5000
    L->>L: accept() returns a connected socket
    L->>P: Submit handle_client(conn, addr)
    P->>H: A worker handles this connection
    C->>H: Send UTF-8 message followed by newline
    H->>H: Read one complete line, up to the size limit
    H-->>C: Send "Received: message" followed by newline
    C->>C: Read one complete response line
    C->>H: Send exit, then close
    H->>H: Close the client connection
```

### Threads, pools, and asyncio at a glance

| Approach | How work is coordinated | Useful when | Important limit |
|---|---|---|---|
| One thread per connection | Start a new thread for every client. | A small learning example or a small number of blocking I/O operations. | Thread count can grow with the number of connections. |
| `ThreadPoolExecutor` | Reuse a fixed number of worker threads. | Blocking I/O work where you want a thread limit. | If every worker waits on a long-lived connection, new work waits in the executor's queue. |
| `asyncio` | One event loop switches between coroutines that yield at `await`. | Many I/O tasks using async-compatible libraries. | Blocking work on the event-loop thread prevents other tasks from progressing. |

Neither threads nor `asyncio` automatically make pure-Python CPU-heavy
calculations run in parallel across cores in conventional GIL-enabled
CPython.

## Message framing

### Why `recv(1024)` is not a message reader

`recv(1024)` means “return up to 1024 bytes.” It does not mean “return one
complete application message.” If a sender transmits two messages, a receiver
might receive both together or parts of them separately.

### Newline-delimited messages in the mini-project

The Day 7 client sends:

```python
(message + "\n").encode("utf-8")
```

The server reads up to a newline with `reader.readline(...)`. The newline
marks the end of one message. The server removes the newline before decoding
the text and adds a newline to its reply so the client can read one response
line.

Both ends must use the same delimiter convention. Without a newline, the
server waits for more bytes until the connection closes or its timeout
expires.

### Four-byte length-prefix example

`TCP_msg_framming.py` uses a header of four bytes:

```text
┌────────────────────────┬──────────────────┐
│ 4-byte unsigned length │ payload bytes    │
└────────────────────────┴──────────────────┘
```

The sender:

1. Encodes the string as UTF-8 bytes.
2. Counts the **bytes** in the encoded payload.
3. Packs that count with `struct.pack("!I", length)`.
4. Sends the header followed by the payload with `sendall()`.

The format string `!I` means a four-byte unsigned integer in network
byte-order (big-endian). The receiver first reads exactly four bytes, unpacks
the length, checks it against the one-megabyte maximum, and then reads exactly
that many payload bytes.

The lesson runs this framing exchange using `socket.socketpair()`. This
creates two connected local stream sockets without using a TCP port. It is a
small way to demonstrate stream framing; the same framing functions can be
used with connected TCP sockets.

> The framing example was repaired so it runs: the original top-level
> `client.sendall(...)` called a method on `xmlrpc.client`, not on a socket,
> and raised `AttributeError`.

## Socket timeouts

A blocking socket operation can wait when the other side is slow or silent.
`socket_timeout.py` calls:

```python
client.settimeout(5)
```

This sets a five-second limit on blocking operations made on that socket. The
script connects to `127.0.0.1:5000`, then waits for data with `recv(1024)`.
Since it does not send a request, it needs a server that accepts the
connection but does not reply. When the read times out, `socket.timeout` is
caught and the script prints:

```text
Operation timed out
```

A timeout is not the same as a successful response, and it does not mean the
server has crashed. It means the client stopped waiting for that operation.
Production clients often have separate connection, read, and overall
request deadlines.

If there is no server listening, `connect()` raises a connection error
instead; this example only catches `socket.timeout`. Start the mini-project
server before the timeout client when following the run commands below.

## Thread pools and cleanup

### `ThreadPoolExecutor`

In `thread_pool_executor.py`:

```python
with ThreadPoolExecutor(max_workers=3) as executor:
    for i in range(10):
        executor.submit(task, i)
```

- `max_workers=3` limits the pool to three worker threads.
- `submit(task, i)` queues a call to `task(i)`.
- Other submitted calls wait until a worker is free.
- The `with` block shuts down the executor and waits for submitted tasks to
  finish before continuing.

The sample task sleeps for two seconds. Ten tasks with three workers therefore
run in several waves, taking roughly eight seconds. Start and completion print
order can vary.

The same file defines a `handle_client(conn, addr)` function using
`try`/`except`/`finally`. That function is an illustration of cleanup; the
top-level thread-pool example does not call it.

### Why cleanup belongs in `finally`

A network operation may finish normally, time out, or fail because a peer
disconnects. A `finally` block ensures cleanup code still runs as the
function exits. Context managers (`with`) offer another reliable way to
close sockets, files, and executors.

### Thread-pool limitation in the mini-project

The mini-project sets `MAX_WORKERS = 5`: at most five handlers run at once.
The server also calls `listen(20)`, which sets the operating-system
connection backlog; it is **not** a limit of 20 active clients.

Connections accepted while all five workers are busy can wait in the
executor's work queue. The standard executor's pending work queue is not
bounded by this code, so this is a learning project, not a fully protected
production service.

## Threading and asyncio

`asynico_and_threading.py` shows three coroutines:

```python
async def task(name):
    print(f"{name} started")
    await asyncio.sleep(2)
    print(f"{name} completed")
```

`asyncio.gather()` runs the three tasks together. Each one reaches
`await asyncio.sleep(2)`, which yields control to the event loop. Their waits
overlap, so the example completes in about two seconds rather than six.

Despite the filename and comparison table, the runnable code in this file
does **not** create threads. It demonstrates `asyncio`; the thread-pool
example is in `thread_pool_executor.py`.

## Run the examples

Run commands from the **repository root**. Use Python 3; no dependencies
need to be installed.

### 1. Comment-only concepts

```bash
python3 "week 3/Day_7/problem_in_day_6.py"
```

This file contains notes and prints nothing.

### 2. Message framing

```bash
python3 "week 3/Day_7/TCP_msg_framming.py"
```

Expected output:

```text
Received: Hello Backend
Received: Second message
```

This demo uses a local socket pair, so it does not need a server terminal.

### 3. Thread-pool tasks

```bash
python3 "week 3/Day_7/thread_pool_executor.py"
```

Ten tasks start and complete in groups of up to three. Each sleeps for two
seconds; the full run takes roughly eight seconds. The exact print order can
vary.

### 4. Asyncio example

```bash
python3 "week 3/Day_7/asynico_and_threading.py"
```

Expected output has `A`, `B`, and `C` start before their completion messages:

```text
A started
B started
C started
A completed
B completed
C completed
```

The order among concurrent tasks can vary.

### 5. Socket timeout example

This example needs a server that accepts a connection but does not send a
reply. One way to demonstrate it is to start the mini-project server first.

**Terminal 1 — start the server:**

```bash
python3 "week 3/Day_7/mini_project/server.py"
```

**Terminal 2 — start the timeout client:**

```bash
python3 "week 3/Day_7/socket_timeout.py"
```

The timeout client sends no message. The server waits for a newline-framed
message, while the client waits for server data. After about five seconds,
the client prints:

```text
Operation timed out
```

The client closes its socket. The server then observes the disconnect and
logs it. Press Ctrl+C in Terminal 1 to stop the server. If port 5000 is
already in use, stop the other local server first or use the same available
port in the server and client files.

### 6. Mini-project with three clients

Use four terminals from the repository root. Start the server in Terminal 4
**first**, then start one client in each of Terminals 1, 2, and 3:

**Terminal 4 — start the server:**

```bash
python3 "week 3/Day_7/mini_project/server.py"
```

**Terminals 1, 2, and 3 — run this command once in each terminal:**

```bash
python3 "week 3/Day_7/mini_project/client.py"
```

Type a different message in each client and press Enter. Type `exit` in each
client to disconnect that client. The server remains available for other
clients. Press Ctrl+C in Terminal 4 to stop it.

Example client session:

```text
Connected to server!
You: Hello from client 1
Server: Received: Hello from client 1
You: exit
```

Example server output:

```text
Server running...
Connected: ('127.0.0.1', <client-port>)
('127.0.0.1', <client-port>): Hello from client 1
Disconnected: ('127.0.0.1', <client-port>)
```

`<client-port>` is selected by the operating system and changes between runs.
With several clients, their connection and message lines may interleave.

## Mini-project walkthrough

### Server configuration

At the top of `mini_project/server.py`:

| Name | Value | Purpose |
|---|---:|---|
| `HOST` | `127.0.0.1` | Accept local connections only. |
| `PORT` | `5000` | TCP port used by both client and server. |
| `MAX_WORKERS` | `5` | Maximum handler threads running in the executor at once. |
| `MAX_MESSAGE_SIZE` | `4096` | Maximum accepted message payload size in bytes. |

The client and server must agree on the same host and port.

### Server handler, step by step

1. `handle_client(conn, addr)` receives the connected socket and peer address
   for one client.
2. `conn.settimeout(60)` limits how long an individual socket operation can
   wait.
3. `conn.makefile("rb")` creates a buffered binary reader so the handler can
   read newline-delimited messages.
4. `reader.readline(MAX_MESSAGE_SIZE + 1)` reads through a newline or up to
   one byte over the limit. The extra byte lets the server detect an
   oversized message.
5. If the read is empty, the client disconnected. If the line is too large
   or has no newline, the handler closes the connection.
6. The server removes the final newline and decodes UTF-8. Invalid UTF-8
   bytes are replaced rather than crashing the handler.
7. If the message is `exit` (case-insensitive), the handler ends the session
   without sending a normal reply.
8. Otherwise, it logs the message and sends `Received: <message>\n`.
9. Timeout and socket errors are logged. The `with` statement and
   `finally`-style cleanup close the connection on every exit path.

### Server listener, step by step

1. `socket.socket(AF_INET, SOCK_STREAM)` creates an IPv4 TCP socket.
2. `setsockopt(SO_REUSEADDR, 1)` helps restart the server after common
   address-reuse situations. It does not allow two active servers to own
   the same address and port.
3. `bind((HOST, PORT))` reserves the local address and port.
4. `listen(20)` starts listening and sets the connection backlog.
5. `accept()` waits for the next incoming connection and returns its
   connection socket and address.
6. `executor.submit(handle_client, conn, addr)` schedules a handler in the
   thread pool. The main thread goes back to `accept()` rather than handling
   that client's messages itself.
7. Ctrl+C raises `KeyboardInterrupt`; the program prints a shutdown message
   and closes the listening socket.

### Client, step by step

1. Create an IPv4 TCP socket and set a ten-second timeout.
2. `connect((HOST, PORT))` connects to the server.
3. `makefile("rb")` gives the client a buffered binary reader.
4. `input("You: ")` waits for a line typed by the user.
5. The client adds `\n`, encodes the message as UTF-8, and sends it with
   `sendall()`.
6. If the user typed `exit`, the client leaves the loop and closes the
   connection.
7. Otherwise, it reads one response line, decodes it, and prints it.
8. A timeout prints `Connection timed out`; a connection failure prints
   `Connection failed: ...`.

### Why use a newline in both directions?

The client sends one line:

```text
Hello from client 1\n
```

The server reads up to the newline, handles one message, and returns one
response line:

```text
Received: Hello from client 1\n
```

The client uses `readline()` to wait for that response boundary. This makes
the small request/reply protocol understandable and avoids assuming one
`recv()` call equals one complete message.

## Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| `ConnectionRefusedError` or `Connection failed` | No server is listening on the configured host and port. | Start `mini_project/server.py` first. |
| `Address already in use` | Another process is listening on port `5000`. | Stop that server with Ctrl+C in its terminal, or change `PORT` in both client and server to the same free port. |
| Server prints `Server running...` and waits | It is waiting for clients in `accept()`. | This is normal; run a client in another terminal. |
| Client prints `Connection timed out` | The socket operation did not complete within the client's ten-second timeout. | Check that the server is running and replying; check that client and server use the same port. |
| Timeout example prints `Operation timed out` | The client connected but received no data before its five-second read deadline. | This is the intended result when using the mini-project server without sending it a message. |
| Server closes a message without replying | The line exceeded the size limit, lacked a newline, or was `exit`. | Send a short message and press Enter; use `exit` only to close the client. |
| Server receives a message but client does not show a response | The response line may not have been framed as expected or the connection closed. | Ensure the server sends the trailing newline and inspect both terminal outputs. |
| Multiple outputs appear in a surprising order | Handler threads run concurrently. | This is expected; timestamps or client identifiers can be added in a larger application. |

## Limitations and safety notes

- The mini-project binds to `127.0.0.1`; other devices cannot connect to it.
- The server limits active handlers to five, but the executor's submitted-job
  queue is not bounded by this program.
- `listen(20)` is the operating-system connection backlog, not a maximum of
  20 active clients.
- A timeout applies to socket operations; it is not automatically a complete
  application-level request deadline.
- The message-size check uses bytes, not characters. UTF-8 characters can
  take more than one byte.
- This project has no authentication or encryption. Do not expose it to an
  untrusted network as-is.
- The examples are for learning, not a production server architecture.

## Practice and self-check

1. Run three clients at once. Does each get its own response?
2. Change `MAX_WORKERS` from five to one. What happens when several clients
   connect and remain idle?
3. In the mini-project, type a long message. What is the server's maximum
   line size?
4. Remove the newline from the client's `sendall()` call. Why might the
   server wait instead of responding?
5. In `TCP_msg_framming.py`, send two messages before receiving either.
   Does the receiver still recover them as two separate messages?
6. Compare the timeout client's five seconds with the mini-project client's
   ten seconds. Which operation is each program waiting on?
7. Why is a fixed thread pool safer than creating an unlimited new thread for
   every client? What limitation remains?

<details>
<summary><strong>Check your understanding</strong></summary>

- **Does TCP preserve `send()` call boundaries?** No. It is a byte stream;
  the application needs framing.
- **What does newline framing mean?** A newline marks the end of each
  message.
- **What does the four-byte prefix contain?** The payload length in bytes,
  encoded as an unsigned integer in network byte order.
- **What does a socket timeout do?** Bounds how long a blocking socket
  operation waits.
- **How many mini-project handlers can run at once?** At most five with
  `MAX_WORKERS = 5`.
- **Does `listen(20)` mean twenty active handler threads?** No; it configures
  the listening socket's pending-connection backlog.
- **Does `asynico_and_threading.py` start threads?** No; it runs async
  coroutines using `asyncio.gather()`.

</details>

## Quick reference

| Code | Purpose |
|---|---|
| `conn.settimeout(seconds)` | Set a timeout on blocking operations for a socket. |
| `conn.recv(size)` | Receive up to `size` bytes; not necessarily one full message. |
| `reader.readline(limit)` | Read a delimited line, up to a maximum byte count. |
| `message.encode("utf-8")` | Convert text to bytes before sending. |
| `data.decode("utf-8")` | Convert received bytes to text. |
| `conn.sendall(data)` | Send all bytes or raise an error. |
| `struct.pack("!I", length)` | Encode a four-byte unsigned length in network byte order. |
| `struct.unpack("!I", header)` | Decode that four-byte length. |
| `ThreadPoolExecutor(max_workers=n)` | Reuse at most `n` worker threads. |
| `executor.submit(function, arg)` | Schedule a function call in the pool. |
| `asyncio.gather(a(), b())` | Run multiple awaitables concurrently and collect results. |
| `finally` / `with` | Ensure resources are released on normal and error exits. |

## Main ideas to remember

1. TCP is a stream: design message framing instead of relying on `recv()`
   boundaries.
2. Timeouts prevent indefinite waits, but callers still need to handle
   timeout and connection errors.
3. A thread pool limits active worker threads and reuses them.
4. Cleanup belongs in `finally` blocks or context managers.
5. Newline framing and length-prefix framing are both valid when both ends
   implement the same protocol.
6. This mini-project is a local learning tool. Production servers also need
   bounded admission, authentication, encryption, monitoring, and deliberate
   shutdown behavior.
