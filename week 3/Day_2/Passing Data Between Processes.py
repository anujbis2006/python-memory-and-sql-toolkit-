# Ab maan le:

# Process 1 ne ek calculation ki.

# Process 2 ko uska result chahiye.

# Lekin dono processes ki memory independent hai.

# Toh data transfer kaise hoga?

# Is problem ka solution hai IPC (Inter-Process Communication).

# IPC ka matlab hai different processes ke beech communication karna.
# 1. Queue
# Queue ek communication mechanism hai jisme ek process data put kar sakta hai aur doosra process data get kar sakta hai.

# Isko FIFO principle follow karne wale structure ki tarah samajh
import multiprocessing

def queue_worker(queue):
    result = 100 + 200
    queue.put(result)

if __name__ == "__main__":

    queue = multiprocessing.Queue()

    p = multiprocessing.Process(
        target=queue_worker,
        args=(queue,)
    )
    p.start()
    result = queue.get()
    p.join()
    print("Result:", result)
    
# Main process Queue se result receive karta hai.
# Important: Queue internally data ko serialize (pickle) karke processes ke beech transfer karti hai. Isliye large objects transfer karna expensive ho sakta hai.
# 2. Pipe
# Pipe bhi processes ke beech communication karne ka mechanism hai.
# Difference:
# - Queue: Multiple producers/consumers ke liye useful.
# - Pipe: Generally do connection endpoints ke beech communication ke liye useful.

# using pipe to send data between processes
import multiprocessing

# - send() = Data bhejna.
# - recv() = Data receive karna.
# - close() = Connection close karna.

def pipe_worker(connection):
    connection.send("Hello from child process")
    connection.close()

if __name__ == "__main__":
    parent_conn, child_conn = multiprocessing.Pipe()
    p = multiprocessing.Process(
        target=pipe_worker,
        args=(child_conn,)
    )
    p.start()
    message = parent_conn.recv()
    print(message)
    p.join()
    parent_conn.close()
