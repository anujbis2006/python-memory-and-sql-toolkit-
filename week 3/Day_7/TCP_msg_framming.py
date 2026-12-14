# # # TCP Message Framing – Extremely Important
# # # Bhai, ye concept dhyan se samajhna. Real backend mein kaafi kaam aayega.

# # # Suppose client ye message send karta hai:
# # # client.sendall(b"HELLO")client.sendall(b"WORLD")


# # # Ab server ye execute karta hai:
# # # data = conn.recv(1024)


# # # Kya server ko guaranteed HELLO aur WORLD separately milenge?

# # # Nahi!

# # # TCP ek byte stream protocol hai. Ye message boundaries preserve nahi karta.

# # # Server ko data is tarah bhi mil sakta hai:
# # # HELLOWORLD


# # # Ya:
# # # HEL
# # # LOWORLD


# # # Ya alag-alag reads mein.

# # # Is problem ko solve karne ke liye humein Message Framing chahiye.
# # # Message framing kya hoti hai?
# # # Receiver ko batana ki ek message kitna bada hai aur message kahan end hota hai.

# # # Do common approaches:
# # # 1. Delimiter-based framing
# # # 2. Length-prefix framing

# # Method 1: Delimiter
# # Example:
# # HELLO\n
# # WORLD\n


# # Yahan \n message terminator hai.

# # Receiver newline aane tak bytes collect karta hai.
# # Method 2: Length Prefix
# # Imagine client message bhejta hai:
# # 5HELLO


# # Iska meaning:
# # - 5 = Message length.
# # - HELLO = Actual message.
# # Receiver pehle length read karega, phir exactly utne bytes collect karega.
# # Length-prefix protocol
# # 00000005

# # Length: 8-byte header in our example below? No — this visual represents the 5-byte payload length conceptually.

# # HELLO

# # 5 bytes of message



# # Ab proper implementation karte hain. Hum 4-byte unsigned integer header use karenge.

# Sender code
import socket
import struct

MAX_MESSAGE_SIZE = 1_000_000


def send_message(conn, message):
    data = message.encode("utf-8")
    if len(data) > MAX_MESSAGE_SIZE:
        raise ValueError("Message too large")
    header = struct.pack("!I", len(data))
    conn.sendall(header + data)


def receive_exactly(conn, size):
    data = bytearray()
    while len(data) < size:
        chunk = conn.recv(size - len(data))
        if not chunk:
            raise ConnectionError("Connection closed")
        data.extend(chunk)
    return bytes(data)


def receive_message(conn):
    header = receive_exactly(conn, 4)
    message_length = struct.unpack("!I", header)[0]
    if message_length > MAX_MESSAGE_SIZE:
        raise ValueError("Message too large")
    payload = receive_exactly(conn, message_length)
    return payload.decode("utf-8")


def main():
    sender, receiver = socket.socketpair()
    try:
        send_message(sender, "Hello Backend")
        send_message(sender, "Second message")

        print("Received:", receive_message(receiver))
        print("Received:", receive_message(receiver))
    finally:
        sender.close()
        receiver.close()


if __name__ == "__main__":
    main()
# Ab samajh kya ho raha hai:

# Step 1:
# header = receive_exactly(conn, 4)

# Exactly 4 bytes read karo.
# Step 2:
# message_length = struct.unpack("!I", header)[0]
# Header se message ki length decode karo.

# Step 3:
# payload = receive_exactly(conn, message_length)
# Exactly utne bytes receive karo.

# Ab message boundaries properly maintain hongi.

# Real-world connection: HTTP, database protocols aur custom TCP protocols mein message framing ya equivalent boundaries define karna important hota hai.
# 4. ThreadPoolExecutor – Unlimited Threads ka alternative
# Day 6 mein humne ye use kiya tha:
# threading.Thread(    target=handle_client,    args=(conn, addr)).start()


# Ab is approach ko improve karte hain.

# Python mein concurrent.futures module hota hai.
# from concurrent.futures import ThreadPoolExecutor


# ThreadPool kya hota hai?

# Imagine ek restaurant mein 5 permanent waiters hain.

# 10 customers aaye:
# - First 5 ko waiters milenge.
# - Baaki 5 queue mein wait karenge.
# - Jaise hi waiter free hoga, next customer handle karega.
# Exactly yahi ThreadPool karta hai.