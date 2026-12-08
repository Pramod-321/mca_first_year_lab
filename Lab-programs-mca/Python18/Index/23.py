#Write a python program to print all perfect numbers between 1 to n.

n = int(input("Enter number: "))

print("Perfect numbers:")

for num in range(1, n+1):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        print(num)