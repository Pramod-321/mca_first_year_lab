import sub
import add
import div
import multi


while True:
    print("1.addition")
    print("2.subtraction")
    print("3.multiplication")
    print("4.Division")

    choice=input("enter the valid choice  here ::")

    if choice == "1":
        a=int(input("enter the first number:"))
        b=int(input("enter the second number :"))
        print("addition",add.add(a,b))
    elif choice == "2":
         a=int(input("enter the first number:"))
         b=int(input("enter the second number :"))
         print("sub",sub.sub(a,b))

    elif choice == "3":
             a=int(input("enter the first number:"))
             b=int(input("enter the second number :"))
             print("multiplication",multi.multi(a,b))
    elif choice == "4":
             a=int(input("enter the first number:"))
             b=int(input("enter the second number :"))
             if b != 0:
                 print("Division of two numbers:", div.multi(a, b))
             else:
                 print("Error: Division by zero is not allowed.")
             print("division", div.div(a,b))


    else:
          print("invalid Choice , Enter correct one")
        
        





































# while True:
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Exit")

#     choice = input("Enter your choice (1-5): ")

#     if choice == '1':
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Addition of two numbers:", add.add(a, b))
#     elif choice == '2':
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Subtraction of two numbers:", operations.sub(a, b))
#     elif choice == '3':
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Multiplication of two numbers:", multi.multi(a, b))
#     elif choice == '4':
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         if b != 0:
#             print("Division of two numbers:", div.multi(a, b))
#         else:
#             print("Error: Division by zero is not allowed.")
#     elif choice == '5':
#         print("Exiting the calculator.")
#         break
#     else:
#         print("Invalid choice. Please try again.")


