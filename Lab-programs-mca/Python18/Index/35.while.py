##Write a python program to find the factors of a number using while loop

n = 12
i = 1

print("Factors using while loop:")

while i <= n:
    if n % i == 0:
        print(i)
    i += 1
