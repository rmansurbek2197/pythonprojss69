import threading
import time

class DistributedLock:
    def __init__(self):
        self.lock = threading.Lock()
        self.is_locked = False

    def acquire(self):
        self.lock.acquire()
        while self.is_locked:
            self.lock.release()
            time.sleep(0.1)
            self.lock.acquire()
        self.is_locked = True
        self.lock.release()

    def release(self):
        self.lock.acquire()
        self.is_locked = False
        self.lock.release()

lock = DistributedLock()

def worker(lock, name):
    lock.acquire()
    print(f"{name} is working")
    time.sleep(2)
    lock.release()

threads = []
for i in range(5):
    thread = threading.Thread(target=worker, args=(lock, f"Thread {i}"))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()