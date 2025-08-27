# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
# Give it at least 5 attributes and 3 methods.
class Superhero:
    # Initializing attributes
    def __init__(self, name, superpower, city):
        self.name = name
        self.superpower = superpower
        self.city = city
        
    def introduce(self):
        return f"I am {self.name}!\n"

    def use_superpower(self):
        return f"Superpower: {self.superpower}\n!"

    def fight_nemesis(self):
        return f"I live in: {self.city}!"