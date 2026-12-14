# Socket Timeout kya hota hai?
# Imagine tu kisi friend ko phone karta hai.

# Friend phone nahi uthata. Tu indefinitely wait nahi karega, right?

# Networking mein bhi same problem hai.

# Suppose:
# data = conn.recv(1024)


# Client ne connection establish kiya, lekin message nahi bheja.

# Server recv() par wait karta rahega.

# Isko blocking operation kehte hain.

# Ab timeout lagate hain:

import socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
client.settimeout(5)
try:
    client.connect(("127.0.0.1", 5000))
    data = client.recv(1024)
except socket.timeout:
    print("Operation timed out")
finally:
    client.close()


# Line-by-line samajh
# client.settimeout(5)


# Maximum 5 seconds tak blocking socket operation wait karega.

# Agar operation time par complete nahi hota, Python socket.timeout exception raise kar sakta hai.
# except socket.timeout:


# Timeout ko gracefully handle kar rahe hain.

# Real backend use cases:
# - API communication
# - Database connections
# - External service calls
# - Network operations
# - Preventing indefinite waits
# Ek important distinction: Socket timeout automatically complete HTTP request timeout policy nahi banata. Production systems mein connect, read aur overall request deadlines separately manage karte hain.