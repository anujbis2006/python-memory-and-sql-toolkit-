import threading
import time

class myThread(threading.Thread):
    def __init__(self, threadID, name, counter):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name
        self.counter = counter

    def print_time(self, threadName, delay, counter):
        while counter:
            time.sleep(delay)
            print("%s: %s %s" % (threadName, time.ctime(time.time()), counter))
            counter -= 1

    def run(self):
        print("Starting " + self.name)

        threadLock.acquire()
        self.print_time(self.name, 1, self.counter)
        threadLock.release()

        print("Exiting " + self.name)

class myThread2(threading.Thread):
    def __init__(self, threadID, name, counter):
        threading.Thread.__init__(self)
        self.threadID = threadID
        self.name = name
        self.counter = counter

    def print_time(self, threadName, delay, counter):
        while counter:
            time.sleep(delay)
            print("%s: %s %s" % (threadName, time.ctime(time.time()), counter))
            counter -= 1

    def run(self):
        print("Starting " + self.name)
        threadLock.release()
        threadLock.acquire()
        self.print_time(self.name, 1, self.counter)

        print("Exiting " + self.name)


# Create new Threads
threadLock = threading.Lock()

thread1 = myThread(1, "Payment", 5)
thread2 = myThread(2, "Sending_email", 5)
thread3 = myThread2(3, "Loading Page", 5)
# Start new Threads
thread1.start()
thread2.start()
thread3.start()
# Wait for both threads to finish
thread1.join()
thread2.join()
thread3.join()

print("Done, exiting main thread.")