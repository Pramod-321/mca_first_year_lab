#  Write a python program to create a person class. Include attributes like name, country and date of birth. 
# Implement a method to determine the person's age. 

class Person:
    def __init__(self, name, country, dob):
        self.name = name
        self.country = country
        self.dob = dob

    def age(self):
        today = date.today()
        age = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            age -= 1

        return age


p = Person("Rahul", "India", date(2005, 5, 10))

print("Name:", p.name)
print("Country:", p.country)
print("Age:", p.age())