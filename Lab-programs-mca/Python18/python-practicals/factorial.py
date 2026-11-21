def factorial(n):
    if n==0 or n==1 :#base case
        return 1
    else:
        return n * factorial(n-1) #this is called recursion function calling itself . 
num=int(input("enter the number here"))
result=factorial(num) #num contains 5, Python calls factorial(5). The 5 is passed into the function and is called n
print("factorial is : " , result)