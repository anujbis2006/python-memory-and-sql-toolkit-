
import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
client.connect(("127.0.0.1", 5000))
print("Connected to server!")
while True:
    message = input("Enter message: ")
    if message.lower() == "exit":
        break
    client.sendall(message.encode())
    response = client.recv(1024)
    print(response.decode())
client.close()


# Is architecture mein:
# - Main thread: Incoming connections accept karta hai.
# - Worker Thread 1: Client A handle karta hai.
# - Worker Thread 2: Client B handle karta hai.
# - Worker Thread 3: Client C handle karta hai.
# Real backend connection:

# Ye pattern small TCP servers aur connection handlers ke liye useful hai.

# Lekin production backend mein har incoming request ke liye unlimited thread create nahi karte. Usse memory aur context-switching overhead badhta hai.

# Isliye production systems mein thread pools, asynchronous I/O, connection limits aur load balancing jaise approaches use hote hain.