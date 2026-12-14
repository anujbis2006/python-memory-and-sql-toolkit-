
import socket

HOST = "127.0.0.1"
PORT = 5000
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
client.settimeout(10)
try:
    client.connect((HOST, PORT))
    print("Connected to server!")
    with client, client.makefile("rb") as reader:
        while True:
            message = input("You: ")
            client.sendall(
                (message + "\n").encode("utf-8")
            )
            if message.lower() == "exit":
                break
            response = reader.readline(4097)
            if not response:
                print("Server disconnected")
                break
            print("Server:", response.decode().strip())
except socket.timeout:
    print("Connection timed out")
except ConnectionError as error:
    print("Connection failed:", error)


# Ab dono clients se messages bhej.

# Test these scenarios:
# 1. Normal messages.
# 2. 5 clients simultaneously.
# 3. Ek client ko 60 seconds idle chhodna.
# 4. Client ko abruptly close karna.
# 5. Server ko Ctrl+C se stop karna.
# 8. Aaj ke concepts ka real-world mapping
# Aaj ka concept	| Real backend application
# Socket timeout	| Prevent indefinite network waits
# Message framing	| Correct protocol communication
# ThreadPool	 | Manage blocking I/O workers
# Exception handling	| Network failure recovery
# Graceful cleanup	| Release resources
# Asyncio	| High-concurrency I/O applications


# ------------------------------------------------------------
# SAMPLE FOUR-TERMINAL RUN
# ------------------------------------------------------------
# Run these commands from the repository root:
# /Users/anujbiswas/Desktop/python-memory and sql-toolkit
#
# IMPORTANT:
# Start Terminal 4 (the server) FIRST and leave it running.
# Then start the clients in Terminals 1, 2, and 3.
# Each client is a separate process connected to the same server.
#
# TERMINAL 1 COMMAND:
# python3 "week 3/Day_7/mini_project/client.py"
#
# TERMINAL 1 SAMPLE OUTPUT:
# Connected to server!
# You: Hello from client 1
# Server: Received: Hello from client 1
# You: exit
#
# TERMINAL 2 COMMAND:
# python3 "week 3/Day_7/mini_project/client.py"
#
# TERMINAL 2 SAMPLE OUTPUT:
# Connected to server!
# You: Hello from client 2
# Server: Received: Hello from client 2
# You: exit
#
# TERMINAL 3 COMMAND:
# python3 "week 3/Day_7/mini_project/client.py"
#
# TERMINAL 3 SAMPLE OUTPUT:
# Connected to server!
# You: Hello from client 3
# Server: Received: Hello from client 3
# You: exit
#
# TERMINAL 4 COMMAND (START THIS TERMINAL FIRST):
# python3 "week 3/Day_7/mini_project/server.py"
#
# TERMINAL 4 SAMPLE OUTPUT:
# Server running...
# Connected: ('127.0.0.1', <client-port>)
# ('127.0.0.1', <client-port>): Hello from client 1
# Disconnected: ('127.0.0.1', <client-port>)
# Connected: ('127.0.0.1', <client-port>)
# ('127.0.0.1', <client-port>): Hello from client 2
# Disconnected: ('127.0.0.1', <client-port>)
# Connected: ('127.0.0.1', <client-port>)
# ('127.0.0.1', <client-port>): Hello from client 3
# Disconnected: ('127.0.0.1', <client-port>)
# ^C
# Server shutting down...
#
# <client-port> is assigned by the operating system and changes each run.
# Connection/message lines from different clients can appear in a different
# order because the server handles clients concurrently.
#
# At the time this sample was captured, port 5000 was already occupied.
# The same project code was tested on a temporary free localhost port.
# If this project prints "Address already in use", stop the old server or
# change PORT to the same available port in BOTH client.py and server.py.