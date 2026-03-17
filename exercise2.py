import threading
import time

# --- SEMAPHORE INITIALIZATION ---
# a=1: Process 1 is allowed to start immediately
# b=0: Process 2 must wait for a signal from P1
# c=0: Process 3 must wait for a signal from P2
a = threading.Semaphore(1)
b = threading.Semaphore(0)
c = threading.Semaphore(0)

def process_1():
    a.acquire()         # wait(a)
    print("H", end="", flush=True)
    print("E", end="", flush=True)
    b.release()         # signal(b) -> Hand off to Process 2

def process_2():
    b.acquire()         # wait(b)
    print("L", end="", flush=True)
    print("L", end="", flush=True)
    c.release()         # signal(c) -> Hand off to Process 3

def process_3():
    c.acquire()         # wait(c)
    print("O", flush=True)

print("--- Starting Simulation (Solution) ---")

# We run it in a loop to prove it works every single time
for i in range(10):
    t1 = threading.Thread(target=process_1)
    t2 = threading.Thread(target=process_2)
    t3 = threading.Thread(target=process_3)
    
    t1.start()
    t2.start()
    t3.start()
    
    # Wait for this round to finish before starting the next 'HELLO'
    t1.join()
    t2.join()
    t3.join()