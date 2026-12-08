# Write a code to return True if the list’s first and last numbers are the same. If the numbers are different, return False.

def check(numbers):
    if numbers[0] == numbers[-1]:
        return True
    else:
        return False

a = [10, 20, 30, 10]

print(check(a))