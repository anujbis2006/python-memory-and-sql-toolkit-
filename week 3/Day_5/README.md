# Week 3 · Day 5 — Computer Networking and Python TCP Sockets

This lesson introduces the basic language of computer networking, then puts
it into practice with a small Python TCP server and client. The server and
client talk to each other on your own computer, so you do not need an
internet connection or any third-party packages.

> **The main idea:** A server waits at an address and port. A client connects
> to it, sends bytes, and receives a reply.

## What you will learn

- What a client and server are.
- How IP addresses and port numbers help locate a program.
- The difference between TCP and UDP at a high level.
- What a TCP connection handshake does.
- How to create, bind, listen, connect, send, receive, and close sockets.
- How to run the included server and client safely on your own computer.

## Contents

- [Start here](#start-here)
- [Networking in simple language](#networking-in-simple-language)
- [How this demo communicates](#how-this-demo-communicates)
- [Day 5 files](#day-5-files)
- [Run the local server and client](#run-the-local-server-and-client)
- [Read the socket code](#read-the-socket-code)
- [Troubleshooting](#troubleshooting)
- [Limitations and safety notes](#limitations-and-safety-notes)
- [Practice and self-check](#practice-and-self-check)
- [Quick reference](#quick-reference)

## Start here

Read and run the files in this order:

1. [`basic_of socket netwroking.py`](./basic_of%20socket%20netwroking.py) —
   learn the core networking terms and ideas.
2. [`server.py`](./server.py) — start a TCP server that waits for one client.
3. [`client.py`](./client.py) — connect to that server, send a message, and
   print its reply.

The filenames contain spelling errors, but the README uses their exact names
so the commands and links work without renaming them.

## Networking in simple language

Imagine sending a letter to a building:

| Networking idea | Simple comparison | In this lesson |
|---|---|---|
| Network | A way for computers and programs to exchange information | The client and server exchange a greeting |
| Client | The one that starts a conversation | `client.py` |
| Server | The one that waits for and responds to a conversation | `server.py` |
| IP address | The building's street address | `127.0.0.1` |
| Port | The room or service inside that building | `5000` |
| Socket | A program's communication endpoint | Python's `socket` object |
| Bytes | The data format sockets send and receive | Encoded greeting and reply |

### Client and server are roles

“Client” and “server” describe what a program is doing in a connection; they
do not have to mean two different kinds of computers. In this example, both
programs run on the same computer:

```text
client.py  ───── connects and sends ─────▶  server.py
client.py  ◀──── sends a reply ──────────  server.py
```

### IP address and port

An IP address identifies a network interface. A port identifies a service
endpoint on that interface. You can think of the address and port together
as the destination for a connection.

This example uses `127.0.0.1`, also called **localhost** or the **loopback
address**. It points back to the same computer. Port `5000` is the port the
server binds to for this demo.

```text
127.0.0.1:5000
└──────┬────┘
       ├─ 127.0.0.1 = this computer
       └─ 5000      = the server's port
```

### TCP and UDP

TCP and UDP are transport protocols: they define how data moves between
network endpoints.

| TCP | UDP |
|---|---|
| Establishes a connection between endpoints. | Sends independent datagrams without TCP's connection setup. |
| Provides a reliable, ordered byte stream. | Does not itself guarantee delivery or ordering. |
| Common for web pages, file transfers, and database connections. | Common when low latency is important and the application can handle loss, such as some live media or game traffic. |
| Used by this lesson's `SOCK_STREAM` sockets. | Not used in these examples. |

TCP provides a reliable, ordered **byte stream**; it does not preserve the
boundaries of separate calls to `send()`. An application protocol must define
how to tell where one message ends and another begins.

### TCP connection handshake

Before application data is exchanged, TCP normally establishes a connection
using a three-step handshake:

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN — request a connection
    S-->>C: SYN-ACK — acknowledge and accept
    C->>S: ACK — confirm
    Note over C,S: TCP connection established; application data can flow
```

The operating system manages this handshake for a TCP socket. The Python
example calls `connect()`; it does not manually send SYN, SYN-ACK, or ACK
messages.

### Raw sockets and HTTP are not the same thing

The examples use a **raw TCP socket**: they send a short string as bytes and
the server sends another short string back. There is no HTTP request line,
HTTP headers, URL route, or JSON body in this exchange.

HTTP is a higher-level application protocol that defines rules for requests
and responses. A web framework such as FastAPI implements HTTP behavior on
top of lower-level networking provided by the operating system and server
software. A simplified web request might look like this:

```text
Browser / frontend
        │ HTTP request
        ▼
FastAPI application ─── query ───▶ Database
        │ HTTP response
        ▼
Browser / frontend
```

So, sockets help explain networking underneath a web application, but these
socket scripts are not themselves a FastAPI or HTTP API.

## How this demo communicates

```mermaid
sequenceDiagram
    participant Server as server.py
    participant Client as client.py
    Server->>Server: Create IPv4 TCP socket
    Server->>Server: Bind 127.0.0.1:5000 and listen
    Client->>Client: Create IPv4 TCP socket
    Client->>Server: connect(127.0.0.1, 5000)
    Server-->>Client: accept connection
    Client->>Server: Send "Hello Server!" as bytes
    Server->>Server: Receive and decode message
    Server-->>Client: Send "Hello from server!" as bytes
    Client->>Client: Receive and decode reply
    Client->>Server: Close connection
    Server->>Server: Close connection and listening socket
```

Both programs must be running in the right order: the server first, then the
client. The server waits at `accept()` until a client connects.

## Day 5 files

| File | Purpose | Important ideas |
|---|---|---|
| [`basic_of socket netwroking.py`](./basic_of%20socket%20netwroking.py) | Introduces networking, clients and servers, IPs, ports, TCP, UDP, and the TCP handshake. | Core vocabulary; this file is explanatory notes. |
| [`server.py`](./server.py) | Listens on `127.0.0.1:5000`, accepts one client, reads one message, replies, and closes. | `socket()`, `bind()`, `listen()`, `accept()`, `recv()`, `send()`, `close()` |
| [`client.py`](./client.py) | Connects to the local server, sends a greeting, receives the reply, and closes. | `connect()`, `encode()`, `recv()`, `decode()`; comments distinguish raw sockets from HTTP APIs. |

## Run the local server and client

Use two terminal windows, with the working directory set to the repository
root. Python 3 is required; the examples use only the standard library.

### Terminal 1: start the server

```bash
python3 "week 3/Day_5/server.py"
```

The server prints:

```text
Server is waiting for clients...
```

It will then wait at `accept()` for a client to connect.

### Terminal 2: run the client

While the server is still running, open a second terminal and run:

```bash
python3 "week 3/Day_5/client.py"
```

The client should print:

```text
Server says: Hello from server!
```

The server terminal should print output similar to:

```text
Server is waiting for clients...
Connected with: ('127.0.0.1', <client-port>)
Client says: Hello Server!
```

The client port is chosen by the operating system, so its number can differ
between runs. After one client has sent a message and received a reply, the
server closes and exits. Start the server again before trying another client
connection.

## Read the socket code

### Server: prepare a place to listen

```python
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen()
```

| Code | Meaning |
|---|---|
| `socket.socket(...)` | Create a socket. |
| `socket.AF_INET` | Use IPv4 addresses. |
| `socket.SOCK_STREAM` | Use TCP's stream-style connection. |
| `bind((host, port))` | Reserve a local address and port for the server. |
| `listen()` | Mark the socket as ready to accept connection requests. |

### Server: accept and communicate

```python
conn, addr = server.accept()
message = conn.recv(1024)
conn.send("Hello from server!".encode())
```

- `accept()` waits for a client. It returns a new connected socket (`conn`)
  and the client's address (`addr`).
- `recv(1024)` waits for data and returns up to 1024 bytes.
- `encode()` converts Python text (a string) into bytes for sending.
- The server uses the connected socket `conn` to exchange data with this
  client. The listening socket `server` is for accepting connections.

### Client: connect and communicate

```python
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))
client.send("Hello Server!".encode())
response = client.recv(1024)
```

- The client creates the same kind of IPv4 TCP socket.
- `connect()` requests a connection to the server's address and port.
- `send()` transmits bytes over the connection.
- `recv(1024)` waits for bytes from the server.
- `decode()` converts the received bytes back into readable text.

### Close resources

Both programs call `close()` when their work is complete. A socket uses
operating-system resources; close it when you no longer need it. In larger
programs, context managers and `try/finally` are useful for ensuring cleanup
even when an error occurs.

## Troubleshooting

| Message or symptom | Likely reason | What to try |
|---|---|---|
| `ConnectionRefusedError` in the client | The server is not running, has already exited, or is listening on another address or port. | Start `server.py` first and check that both files use `127.0.0.1` and port `5000`. |
| `Address already in use` in the server | Another process is still using port `5000`, possibly an earlier server run. | Wait for that process to exit or choose another unused port in both files. |
| The server appears to hang at `accept()` | This is expected: it is waiting for a client connection. | Run `client.py` in a second terminal. |
| The client appears to hang at `recv()` | It connected, but the server has not sent a reply yet. | Check the server terminal and ensure the server code reached its `send()` call. |
| `UnicodeDecodeError` | Received bytes are not valid text in the encoding expected by `decode()`. | Confirm both programs agree on the message encoding; these examples use UTF-8 by default. |

## Limitations and safety notes

These are learning examples, not a production-ready server:

- The server handles **one connection** and then exits.
- It receives one short message and replies once.
- `recv(1024)` means “read up to 1024 bytes,” not “read one complete
  application message.” TCP is a stream, so larger or multiple messages need
  a framing rule, such as a length prefix or delimiter.
- For production code, use a `with` statement or `try/finally`, handle
  connection errors, define message boundaries, and consider timeouts.
- This server binds to `127.0.0.1`, so it is intended for local practice and
  is not listening for connections from other devices on the network.

Only run network code you understand. This demo is limited to loopback
communication between programs on your own machine.

## Practice and self-check

Try these after the first successful run:

1. Change the greeting in `client.py`. What does the server print?
2. Change the reply in `server.py`. What does the client print?
3. Change the port in **both** files to another available port. What happens
   if you update only one file?
4. Run the client before starting the server. Which error appears, and why?
5. In your own words, what is the difference between the listening socket
   (`server`) and the connected socket (`conn`)?

<details>
<summary><strong>Check your understanding</strong></summary>

- **Who starts the connection in this example?** The client, by calling
  `connect()`.
- **What is `127.0.0.1`?** The loopback address that points to this computer.
- **What does port `5000` identify?** The server endpoint the client connects
  to on that computer.
- **Why call `encode()` before sending text?** Socket APIs send bytes, so text
  must be converted to bytes.
- **Does `recv(1024)` always return exactly one complete message?** No. It
  returns up to 1024 bytes currently available; TCP does not preserve message
  boundaries.
- **Does this server keep running for many clients?** No. It accepts one
  client, responds, closes, and exits.

</details>

## Quick reference

| Socket operation | Role | What it does |
|---|---|---|
| `socket.socket(AF_INET, SOCK_STREAM)` | Client and server | Create an IPv4 TCP socket. |
| `server.bind((host, port))` | Server | Choose the local address and port to listen on. |
| `server.listen()` | Server | Prepare to accept connection requests. |
| `server.accept()` | Server | Wait for a client and return a connected socket plus its address. |
| `client.connect((host, port))` | Client | Connect to the server. |
| `conn.recv(size)` | Both | Receive up to `size` bytes. |
| `conn.send(data)` | Both | Send bytes over a connected socket. |
| `text.encode()` | Before sending text | Convert a string into bytes. |
| `data.decode()` | After receiving text | Convert bytes into a string. |
| `socket.close()` | Both | Release the socket resource. |

## Main ideas to remember

1. The client starts a connection; the server waits for one.
2. An IP address identifies where to connect; a port identifies the service.
3. `SOCK_STREAM` creates a TCP socket.
4. Socket communication sends bytes, so encode text before sending and decode
   received text.
5. `recv(n)` reads up to `n` bytes; it does not define application message
   boundaries.
6. This is a local, one-client learning demo—not a complete internet-facing
   server.
