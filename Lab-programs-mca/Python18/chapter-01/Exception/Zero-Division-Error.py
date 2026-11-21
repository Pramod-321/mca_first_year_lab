try :
    a=int(input("enter the first number :"))
    b=10/a
    print("result " , b)
except ZeroDivisionError:
    print("error : Cannot be divided by zero")


