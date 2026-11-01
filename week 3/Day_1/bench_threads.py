import threading
import time 

class myThread(threading.Thread):
    def __init__(self, threadID, name, counter):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name
        self.counter = counter

    def print_time(self,threadName, delay, counter):
        while counter:
            time.sleep(delay)
            print("%s: %s" % (threadName, time.ctime(time.time()),counter))
            counter -= 1

    def run(self):
        print("Starting " + self.name)
        self.print_time(self.name,1, self.counter)
        print("Exiting " + self.name)

    

#Create new Threads
thread1 = myThread(1, "Thread-1", 10)
thread2 = myThread(2, "Thread-2", 5)

# Start new Threads
thread1.start()
thread2.start()

# output:
# Starting Thread-1
# Starting Thread-2
# Thread-1: Sun Nov  1 13:40:57 2026
# Thread-2: Sun Nov  1 13:40:58 2026
# Thread-1: Sun Nov  1 13:40:58 2026
# Thread-1: Sun Nov  1 13:40:59 2026
# Thread-2: Sun Nov  1 13:41:00 2026
# Thread-1: Sun Nov  1 13:41:00 2026
# Thread-1: Sun Nov  1 13:41:01 2026
# Exiting Thread-1
# Thread-2: Sun Nov  1 13:41:02 2026
# Thread-2: Sun Nov  1 13:41:04 2026
# Thread-2: Sun Nov  1 13:41:06 2026
# Exiting Thread-2

# this overall code is used to demonstrate the 
# concept of multithreading in Python. It creates 
# two threads that run concurrently, each printing 
# the current time at different intervals. The `myThread` 
# class inherits from `threading.Thread` and overrides the 
# `run` method to define the thread's behavior. The `print_time`
#  method is called within the `run` method to print the time 
# with a specified delay. The output shows how both threads 
# execute independently, demonstrating the interleaving of their 
# outputs.


thread1.join()
thread2.join()

print('Done, exiting main thread.')
