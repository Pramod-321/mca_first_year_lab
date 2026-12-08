# Write a python program to handle multiple exceptions.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Division =", a / b)

except ValueError:
    print("Error: Enter numbers only")

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except TypeError:
    print("Error: Invalid data type")

except Exception as e:
    print("Error:", e)