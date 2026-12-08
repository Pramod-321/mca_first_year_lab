#Write a python code to check if the given number is palindrome

num = 121

temp = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print("Number is Palindrome")
else:
    print("Number is not Palindrome")