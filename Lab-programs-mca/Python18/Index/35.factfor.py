#Write a python program to find the factors of a number using for loop

n = 12

print("Factors using for loop:")

for i in range(1, n + 1):
    if n % i == 0:
        print(i)