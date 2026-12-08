# Write a python program to demonstrate comprehension for list, tuple, set and dict.


# List comprehension
list1 = [i*i for i in range(1, 6)]
print("List:", list1)

# Tuple comprehension
tuple1 = tuple(i*i for i in range(1, 6))
print("Tuple:", tuple1)

# Set comprehension
set1 = {i*i for i in range(1, 6)}
print("Set:", set1)

# Dictionary comprehension
dict1 = {i: i*i for i in range(1, 6)}
print("Dictionary:", dict1)