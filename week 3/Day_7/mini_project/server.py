
import socket
from concurrent.futures import ThreadPoolExecutor


HOST = "127.0.0.1"
PORT = 5000

MAX_WORKERS = 5
MAX_MESSAGE_SIZE = 4096
def handle_client(conn, addr):
    print(f"Connected: {addr}")
    try:
        conn.settimeout(60)
        with conn, conn.makefile("rb") as reader:
            while True:
                line = reader.readline(
                    MAX_MESSAGE_SIZE + 1
                )
                if not line:
                    break
                if len(line) > MAX_MESSAGE_SIZE:
                    break
                if not line.endswith(b"\n"):
                    break
                message = line[:-1].decode(
                    "utf-8",
                    errors="replace"
                )
                if message.lower() == "exit":
                    break
                print(f"{addr}: {message}")
                response = f"Received: {message}\n"
                conn.sendall(response.encode("utf-8"))
    except socket.timeout:
        print(f"Timeout: {addr}")
    except OSError as error:
        print(f"Network error: {error}")
    finally:
        print(f"Disconnected: {addr}")

def main():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )
    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )
    server.bind((HOST, PORT))
    server.listen(20)
    print("Server running...")
    try:
        with ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:
            while True:
                conn, addr = server.accept()
                executor.submit(
                    handle_client,
                    conn,
                    addr
                )
    except KeyboardInterrupt:
        print("\nServer shutting down...")
    finally:
        server.close()
if __name__ == "__main__":
    main()


# Is project mein kya naya hai?
# Code	| Purpose
# ThreadPoolExecutor | 	Limited worker threads
# settimeout(60)	| Inactivity timeout
# "makefile(""rb"")" | 	Buffered line reading
# readline() | 	Newline-based message framing
# sendall()	| Complete response sending
# finally	| Cleanup
# KeyboardInterrupt	 | Ctrl+C shutdown
# Note: Ye learning project hai, production-grade server nahi. Executor ke pending tasks ki queue bounded nahi hai, aur shutdown ke waqt active connections ko explicitly manage karna baaki hai. Production mein connection admission limits, bounded queues aur coordinated shutdown bhi implement karte hain.