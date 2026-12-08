#Write a python program to demonstrate parameterized constructor. 

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def Display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student("Harshya", 22)
s1.Display()