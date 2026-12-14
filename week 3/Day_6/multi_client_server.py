
import socket
import threading


def handle_client(conn, addr):
    print(f"Connected: {addr}")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode()
            print(f"{addr}: {message}")
            response = f"Server received: {message}"
            conn.sendall(response.encode())

    except ConnectionError:
        print(f"Connection error: {addr}")
    finally:
        conn.close()
        print(f"Disconnected: {addr}")

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)
server.bind(("127.0.0.1", 5000))
server.listen()
print("Server started...")
while True:
    conn, addr = server.accept()
    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )
    thread.start()

# Ab iska execution flow samajh.
# Part A: handle_client()
# def handle_client(conn, addr):


# Ye function har connected client ke liye execute hoga.

# Suppose:
# - Client A connect hua → Thread A.
# - Client B connect hua → Thread B.
# - Client C connect hua → Thread C.
# Har thread apne client ka data handle karega.
# Part B: recv()
# data = conn.recv(1024)


# Ye particular client ka message receive karega.

# Agar client connection close kar deta hai, toh TCP stream par recv() empty bytes b'' return karta hai.

# Isliye:
# if not data:    break


# Connection close karne ke liye loop break ho jaata hai.
# Part C: Server response
# response = f"Server received: {message}"conn.sendall(response.encode())


# Server client ko response send karta hai.

# sendall() poora data send karne ki koshish karta hai, jab tak data send na ho jaaye ya error na aaye.
# Part D: Thread creation
# Ye sabse important part hai:
# thread = threading.Thread(    target=handle_client,    args=(conn, addr))thread.start()


# Jaise hi naya client connect hota hai, server ek worker thread start kar deta hai.

# Aur main server loop next client ka wait karta rehta hai.

# Yahi concurrency ka practical use hai.