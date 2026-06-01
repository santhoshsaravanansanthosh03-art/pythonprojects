class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Example usage
rect1 = Rectangle(10, 5)
rect2 = Rectangle(7, 3)

print("Area of rect1:", rect1.area())
print("Area of rect2:", rect2.area())
