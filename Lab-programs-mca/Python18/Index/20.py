# Write a python program to demonstrate single tasking handle by one thread.

import threading

def task():
    for i in range(1, 6):
        print("Task:", i)

t = threading.Thread(target=task)

t.start()
t.join()

print("Main thread completed")