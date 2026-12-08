# Write a python program to merge the two dictionaries.

dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

dict3 = {**dict1, **dict2}

print("Merged dictionary:", dict3)