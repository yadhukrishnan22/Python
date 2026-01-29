import threading

import time
def print_thread_names():
    print("Current thread name:", threading.current_thread().name)
# Create multiple threads
threads = []
for i in range(7):
    thread = threading.Thread(target=print_thread_names)
    threads.append(thread)
    thread.start()
    time.sleep(2)

# Wait for all threads to complete
for thread in threads:
    thread.join()
