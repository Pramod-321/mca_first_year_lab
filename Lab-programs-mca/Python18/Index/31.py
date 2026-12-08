#Write a python program example to show the working of multiple inheritance.

class Father:
    def father(self):
        print("This is Father class")

class Mother:
    def mother(self):
        print("This is Mother class")

class Child(Father, Mother):
    def child(self):
        print("This is Child class")

obj = Child()

obj.father()
obj.mother()
obj.child()