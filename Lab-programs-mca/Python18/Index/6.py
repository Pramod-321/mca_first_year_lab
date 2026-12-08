def prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

num = int(input("Enter number: "))

if prime(num):
    print("Prime number")
else:
    print("Not prime number")