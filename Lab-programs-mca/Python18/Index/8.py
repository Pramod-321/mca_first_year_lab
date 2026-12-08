#Write a python code to accept a string from the user and display characters present at an even index number

s = input("Enter string: ")

for i in range(len(s)):
    if i % 2 == 0:
        print(s[i])