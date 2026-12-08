# Write a python program to create a class representing a Circle. 
# Include methods to calculate its area and perimeter. 

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius


c = Circle(5)

print("Area of Circle:", c.area())
print("Perimeter of Circle:", c.perimeter())