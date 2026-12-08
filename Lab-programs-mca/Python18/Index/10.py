# Write a python program to demonstrate global and nonlocal keyword using function.

import threading

balance = 0
lock = threading.Lock()

def add():
    global balance

    for i in range(1000):
        with lock:
            balance += 1

t1 = threading.Thread(target=add)
t2 = threading.Thread(target=add)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance =", balance)