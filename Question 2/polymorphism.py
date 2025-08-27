# Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).
# Defines the base class
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        print(f"{self.name} is moving.")

# Defines the Car subclass which inherits from Vehicle
class Car(Vehicle):
    def move(self):
        # This method overrides the base class's move()
        print(f"The {self.name} is driving a car.")

# Defines the Plane subclass which inherits from Vehicle
class Plane(Vehicle):
    def move(self):
        # This method also overrides the base class's move()
        print(f"The {self.name} is flying aeroplane.")

# Create a function that can accept any object that has a 'move' method
def perform_action(vehicle):
    vehicle.move()

# Create instances of the subclasses
my_car = Car("Ford")
my_plane = Plane("Boeing")

# Call the function with different objects.
# The 'perform_action' function doesn't need to know if the object is a Car or a Plane.
# It simply calls the move() method, and polymorphism ensures the correct version is executed.
perform_action(my_car)
perform_action(my_plane)