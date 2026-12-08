# Write a python code to create a new list such that the latest list should contain odd numbers
#  from the first list and even numbers from the second list.


list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]

new_list = []

for i in list1:
    if i % 2 != 0:
        new_list.append(i)

for i in list2:
    if i % 2 == 0:
        new_list.append(i)

print("New List:", new_list)