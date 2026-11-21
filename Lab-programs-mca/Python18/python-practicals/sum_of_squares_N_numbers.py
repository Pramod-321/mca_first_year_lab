def sum_of_squares(n):
    total=0
    for i in range(1,n+1):
        total =total + (i*1)
    return total 
num=int(input("enter the number here"))
result=sum_of_squares(num)
print("sum of squares",result)
