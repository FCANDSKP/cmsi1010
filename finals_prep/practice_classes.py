from dataclasses import dataclass

class Rectangle: # Method 1
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width

r = Rectangle(5, 10)
print(r.area())

class Rectangle: # Method 2
    height = int
    width = int

    def post__init__(self):
        if self.height <= 0 or self.width <= 0:
            raise ValueError("Height and width must be positive integers")

    def area(self):
        return self.height * self.width

r1 = Rectangle(25, 10)
r2 = Rectangle(25, 10)
print(r1.area())
print(r2.area())
print(r1 == r2)
r3 = r1
print(r1 == r3)
print(r1 is r3)



