
import socket

# Create client socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Connect to server
client.connect(("127.0.0.1", 5000))

# Send message
client.send("Hello Server!".encode())

# Receive response
response = client.recv(1024)

print("Server says:", response.decode())

# Close connection
client.close()
# Ab is concept ko apne future E-commerce project se connect kar.

# Imagine:
# 1. Customer website open karta hai.
# 2. Frontend backend server ko request bhejta hai.
# 3. Backend request receive karta hai.
# 4. Backend PostgreSQL se products fetch karta hai.
# 5. Backend response return karta hai.
# Tera FastAPI server bhi underlying networking sockets use karta hai.

# Ek important distinction: Raw socket programming aur HTTP API development same cheez nahi hain. HTTP ek application-layer protocol hai jo TCP jaise transport mechanisms ke upar kaam karta ha