# Write a python program to return a new set with unique items 
# from both sets by removing duplicates. 

set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

new_set = set1.union(set2)

print("First Set:", set1)
print("Second Set:", set2)
print("New Set without duplicates:", new_set)