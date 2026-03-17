import threading
import time
import random

# Shared Resources
buffer = [None] * 100
in_ptr = 0
out_ptr = 0

# --- CRITICAL: CHECK THESE INITIAL VALUES ---
# mutex = 1 (Allows the first producer to enter)
# empty = 50 (Allows 50 pairs to be created)
# full = 0 (Consumer must wait until first pair is ready)
mutex = threading.Semaphore(1)
empty = threading.Semaphore(50) 
full = threading.Semaphore(0)

def producer(id):
    global in_ptr
    while True:
        empty.acquire() # Wait for space
        mutex.acquire() # Lock buffer
        
        # Critical Section
        buffer[in_ptr] = f"P1_{id}"
        buffer[in_ptr+1] = f"P2_{id}"
        print(f"Producer {id} stored pair at {in_ptr}, {in_ptr+1}")
        in_ptr = (in_ptr + 2) % 100
        
        mutex.release() # Unlock
        full.release()  # Signal consumer
        time.sleep(random.uniform(0.1, 0.3))

def consumer():
    global out_ptr
    while True:
        full.acquire() # Wait for data
        
        # Critical Section
        p1 = buffer[out_ptr]
        p2 = buffer[out_ptr+1]
        print(f"Consumer fetched: {p1}, {p2}")
        out_ptr = (out_ptr + 2) % 100
        
        empty.release() # Signal space is free
        time.sleep(random.uniform(0.1, 0.3))

print("--- Starting Simulation (Solution) ---")
# Start consumer
t_cons = threading.Thread(target=consumer, daemon=True)
t_cons.start()

# Start 3 producers
for i in range(3):
    t_prod = threading.Thread(target=producer, args=(i,), daemon=True)
    t_prod.start()

# IMPORTANT: Keep the main thread alive so you can see the output
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopped.")