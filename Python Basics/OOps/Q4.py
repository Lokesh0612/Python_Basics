# Q4. Create a class Car with:
# •	instance attribute mileage
# •	class attribute wheels = 4
# Add an instance method display_specs() that prints mileage and wheels.
# Then change wheels using a class method, and print again.

class Car:
    wheels=4
    def __init__(self,mileage):
        self.mileage=mileage
    @classmethod
    def pk(cls,wheels):
        cls.wheels=wheels
    def display_specs(self):
        return self.mileage,self.wheels
obj=Car(20)
obj.pk(6)
print(obj.display_specs())
