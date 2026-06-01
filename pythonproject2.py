class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def display(self):
        print(f"Laptop Brand: {self.brand}, Price: ₹{self.price}")


# Creating objects
laptop1 = Laptop("Lenovo", 55000)
laptop2 = Laptop("Dell", 62000)

# Displaying details
laptop1.display()
laptop2.display()
