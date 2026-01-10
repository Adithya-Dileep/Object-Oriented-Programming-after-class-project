class BMW:
    """Represents a BMW car."""
    def _init_(self, model):
        self.model = model
    def sound(self):
        """Prints the characteristic sound of a BMW."""
        print(f"The {self.model} goes 'Vrooom'!")
class Ferrari:
    """Represents a Ferrari car."""
    def _init_(self, model):
        self.model = model
    def sound(self):
        """Prints the characteristic sound of a Ferrari."""
        print(f"The {self.model} goes 'Rumble Rumble'!")
# Create instances of both classes
car1 = BMW("M4")
car2 = Ferrari("488")
# Demonstrate polymorphism
# We can treat objects of different types as objects of a common type (e.g., 'car')
# and call the same method (e.g., 'sound()') on them.
for car in [car1, car2]:
    car.sound()