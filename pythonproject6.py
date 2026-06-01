class Animal:
    def sound(self):
        print("Some generic animal sound")

class Cat(Animal):
    def sound(self):
        print("Meow")


# Example usage
animal = Animal()
cat = Cat()

animal.sound()  # Calls Animal's method
cat.sound()     # Calls Cat's overridden method
