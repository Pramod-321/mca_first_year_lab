# Write a multithreading program, where one thread prints square of a number and another thread prints factorial of a number.
#  Also display the total time taken for the execution.


import threading
import time

def square(n):
    print("Square:", n * n)

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial:", fact)

start = time.time()

t1 = threading.Thread(target=square, args=(5,))
t2 = threading.Thread(target=factorial, args=(5,))

t1.start()
t2.start()

t1.join()
t2.join()

end = time.time()

print("Total time taken:", end - start, "seconds")