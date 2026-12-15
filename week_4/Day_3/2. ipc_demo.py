# What is a Pipe?
# A Pipe is an IPC mechanism used to send data from one process to another.

# Think of it like a communication channel:
# slideserve.com


# For example:
# - Parent process sends a message.
# - Child process receives the message.
# - Child sends a response.
# - Parent receives the response.
# Create ipc_demo.py
# We'll use Python's multiprocessing module.


from multiprocessing import Process, Pipe


def child_process(connection):

    message = connection.recv()
    print("Child received:", message)

    connection.send("Hello Parent, message received!")

    connection.close()


if __name__ == "__main__":

    parent_connection, child_connection = Pipe()

    process = Process(
        target=child_process,
        args=(child_connection,)
    )

    process.start()

    parent_connection.send("Hello Child!")

    response = parent_connection.recv()

    print("Parent received:", response)

    process.join()

    parent_connection.close()
# OUTPUT:
# Child received: Hello Child!
# Parent received: Hello Parent, message received!

# Understand the important code
# Code	Meaning
# Pipe()	Creates a communication channel
# Process()	Creates a child process
# send()	Sends data
# recv()	Receives data
# start()	Starts child process
# join()	Waits for child


# What is Shared Memory?
# Shared Memory is another IPC mechanism.

# It allows multiple processes to access the same region of memory.
# linkedin.com


# Example:
# - Process A writes a value into shared memory.
# - Process B reads that same value.
# - Both processes use the same memory region.
# Difference between Pipe and Shared Memory:
# Pipe	Shared Memory
# Data is sent through a communication channel	Processes access a common memory region
# Usually involves sending and receiving	Direct access to shared region
# Convenient for simple communication	Useful for sharing larger amounts of data
# Data access is managed through the pipe	Requires synchronization when processes modify shared data
# Important: Shared memory needs proper synchronization, such as locks, when multiple processes can modify the same data.
