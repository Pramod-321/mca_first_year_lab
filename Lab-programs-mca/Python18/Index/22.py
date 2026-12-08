
# Write a python program to find all prime factors of a number.
n = int(input("Enter number: "))

print("Prime factors:")

i = 2

while i <= n:
    if n % i == 0:
        print(i)
        n = n // i
    else:
        i += 1