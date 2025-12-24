"""Q7. Create:
• Class Sorter with change(strategy) method. Separate strategy classes: BS, MS, QS,
each implementing a different logic method.
Demonstrate how polymorphism can be achieved without inheritance by using
interchangeable strategy objects."""

class Sorter:
    def change(self,str):
        str.logic()
class bs:
    def logic(self):
        print("Some")
class ms:
    def logic(self):
        print("Thing")
class qs:
    def logic(self):
        print("Some Thing")
s=Sorter()
l1=bs()
l2=ms()
l3=qs()
s.change(l1)
s.change(l2)
s.change(l3)

