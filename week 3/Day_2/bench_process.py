import multiprocessing as mp
def print_numbers():
    for i in range(5):
        print(i)

if __name__ == "__main__":
    p = mp.Process(target=print_numbers)
    p.start()
    p.join()

    print("Process finished.")



import multiprocessing
import time

def worker():
    print("Worker started")
    time.sleep(3)
    print("Worker finished")
if __name__ == "__main__":
    p = multiprocessing.Process(target=worker)
    p.start()
    print("Is process running?", p.is_alive())
    p.join()
    print("Is process running?", p.is_alive())

# Output:
# Worker started
# Is process running? True
# Worker finished
# Is process running? False