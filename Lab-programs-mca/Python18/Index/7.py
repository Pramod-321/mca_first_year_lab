# aeiou
# Write a program that accept the string from user and display the same string after removing vowels from it.

s = input("Enter string: ")

result = ""

for ch in s:
    if ch.lower() not in "aeiou":
        result += ch

print("String without vowels:", result)