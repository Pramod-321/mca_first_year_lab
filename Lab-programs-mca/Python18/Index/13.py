# Write a python program to demonstrate fibonacci series using yield keyword.

def fibonacci(n):
    a, b = 0, 1

    for i in range(n):
        yield a
        a, b = b, a+b

n = int(input("Enter number: "))

for num in fibonacci(n):
    print(num, end=" ")