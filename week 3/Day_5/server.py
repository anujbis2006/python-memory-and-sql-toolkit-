
import socket

# 1. Create socket
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# 2. Bind IP and port
server.bind(("127.0.0.1", 5000))

# 3. Listen for connections
server.listen()

print("Server is waiting for clients...")

# 4. Accept client connection
conn, addr = server.accept()

print("Connected with:", addr)

# 5. Receive data
message = conn.recv(1024)

print("Client says:", message.decode())

# 6. Send response
conn.send("Hello from server!".encode())

# 7. Close connection
conn.close()
server.close()

# Ab ek-ek line samajh.

# 1. socket.socket()
# server = socket.socket(    socket.AF_INET,    socket.SOCK_STREAM)



# Iska meaning:
# - AF_INET = IPv4 addressing.
# - SOCK_STREAM = TCP socket.
# Matlab hum TCP-based IPv4 communication create kar rahe hain.

# 2. bind()
# server.bind(("127.0.0.1", 5000))



# Server ko IP aur port assign kar diya.

# 3. listen()
# server.listen()



# Ab server incoming TCP connections accept karne ke liye ready hai.

# 4. accept()
# conn, addr = server.accept()



# Ye important hai.

# Jab client connect karta hai:
# - conn = Us client ke saath communication socket.
# - addr = Client ka address.
# Note: accept() blocking operation hai. Client aane tak execution wait karega.

# 5. recv()
# message = conn.recv(1024)



# Client se maximum 1024 bytes receive karo.

# 6. send()
# conn.send("Hello from server!".encode())



# Server client ko response bhej raha hai.

# encode() string ko bytes mein convert karta hai.

# Networking sockets bytes ke saath communicate karte hain.