class AgeInvalidException(Exception):
    pass
def checkage(age):
    if age<0:
        raise ValueError ("age can't be negative")
        return age
age=int(input("enter the age here :: "))
try : 
    checkage(age)
except ValueError as e :
    print ("error:",e)
finally:
    print("code executed")
