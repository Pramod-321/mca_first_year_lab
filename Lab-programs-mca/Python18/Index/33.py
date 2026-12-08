#Write a python program to print even numbers in a list.

numbers = [10, 15, 20, 25, 30, 35, 40]

print("Even numbers are:")

for i in numbers:
    if i % 2 == 0:
        print(i)