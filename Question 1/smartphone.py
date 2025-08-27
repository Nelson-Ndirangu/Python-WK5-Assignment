# Exploring polymorphism and encapsulation with a Smartphone class and extending the Superhero class.
from superhero import Superhero
class Smartphone(Superhero):
    def __init__(self, brand, model, os, storage, camera_megapixels):
        super().__init__(name=model, superpower=os, city=brand)  # Using superhero attributes for smartphone
        self.storage = storage
        self.camera_megapixels = camera_megapixels

    def get_specs(self):
        return (f"Brand: {self.city}, Model: {self.name}, OS: {self.superpower}, "
                f"Storage: {self.storage}GB, Camera: {self.camera_megapixels}MP")

    def is_high_end(self):
        return self.storage >= 128 and self.camera_megapixels >= 12

    def get_brand_info(self):
        return f"This smartphone is made by {self.city}."
