#Generate a python list of all the even numbers between 1 to 50.

even = []

for i in range(1, 51):
    if i % 2 == 0:
        even.append(i)

print("Even numbers:", even)