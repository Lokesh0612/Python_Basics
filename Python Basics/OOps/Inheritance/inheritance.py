"""Create a class Vehicle with attributes brand and speed.
Add a method show_details() that prints the brand and speed.

Then create a subclass Car that inherits from Vehicle and adds an attribute seats.
Override the show_details() method to also print the number of seats.

Create an object of Car and display all its details.
"""


class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def show_details(self):
        print("brand:",self.brand)
        print("speed:",self.speed)
class Car(Vehicle):
    def __init__(self,brand,speed,seats):
        super().__init__(brand,speed)
        self.seats=seats
    def show_details(self):
        super().show_details()
        print("seats:",self.seats)

obj1=Car("Audi",150,4)
obj1.show_details()

