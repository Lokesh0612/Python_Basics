# Q5. Create a class Temperature with:
# •	instance attribute celsius
# •	a static method to_fahrenheit(celsius)
# •	an instance method show_conversion() that uses the static method to print both values.
class Temperature:

    def __init__(self,celsius):
        self.celsius=celsius
    @staticmethod
    def to_fahrenheit(celsius):
        return celsius*10
    def show_conversion(self):
        return self.celsius,Temperature.to_fahrenheit()
obj1=Temperature(10)
print(obj1.show_coversion())