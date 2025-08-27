# Code for book that will inherit from superhero
from superhero import Superhero

class Book(Superhero):  
    def __init__(self, title, author, genre, pages, publisher):
        super().__init__(name=title, superpower=author, city=publisher)  # Using superhero attributes for book
        self.genre = genre
        self.pages = pages
        self.publisher = publisher

    def get_summary(self):
        return f"'{self.name}' by {self.superpower} is a {self.genre} book published by {self.publisher}."

    def is_long_book(self):
        return self.pages > 300

    def get_publisher_info(self):
        return f"This book is published by {self.publisher}."