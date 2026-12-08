#Write a python program to check whether an n-digit integer is an armstrong number or not.

num = int(input("Enter number: "))

temp = num
digits = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == num and num >= 0:
    print("Armstrong number")
else:
    print("Not Armstrong number")