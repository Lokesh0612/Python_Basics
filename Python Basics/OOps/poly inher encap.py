# Q. implement encapsulation,
# inheritance, polymorphism in a single program
class RBI:
    def _init_(self,name):
        self.name=name
        self.type="Savings"
        self._balance=0
        self.__pin=1234
    def deposite(self,amount):
        self._balance+=amount
    @property
    def atmpin(self):
        return self.__pin

    @atmpin.setter
    def atmpin(self, value):
        self.__pin = value
class Axis(RBI):
    def __init__(self,name):
        super()._init_(name)
        self.tax=100
    def show_balance(self):
        return self._balance

    def deposite(self,amount):
        self._balance=(self._balance+amount)-self.tax
a1=Axis("Keerthi")
print(a1.show_balance())
print(a1.atmpin)
a1.atmpin=4567
print(a1.atmpin)
a1.deposite(100000)
print(a1.show_balance())