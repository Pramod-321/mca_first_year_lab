# Accept the number of elements
n = int(input("Enter the number of elements (n): "))

elements = set()

# Accept n elements from the user
for i in range(n):
    ch = input(f"Enter element {i + 1} (0-9, A-Z, or a-z): ")
    elements.add(ch)

# i) Display the set elements
print("\ni) Set elements:", elements)

# ii) Length of set
print("ii) Length of set:", len(elements))

# iii) Count digits, lowercase letters, and uppercase letters
digits = 0
lowercase = 0
uppercase = 0

for item in elements:
    if item.isdigit():
        digits += 1
    elif item.islower():
        lowercase += 1
    elif item.isupper():
        uppercase += 1

print("iii) Counts:")
print("   Digits:", digits)
print("   Lowercase letters:", lowercase)
print("   Uppercase letters:", uppercase)
