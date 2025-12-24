'''Q1. Create a class Student with instance attributes name and marks.
Add an instance method is_passed() that returns True if marks > 40.
Then create 2 student objects and print whether each has passed or failed.
'''
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        if self.marks>40:
            return True
        else:
            return False
s1=Student("lokesh",90)
s2=Student("sai",39)
s1.is_passed()
print(s1)

if s1.is_passed():
    print(s1.name,"is passed")
else:
    print(s1.name,"is fail")

if s2.is_passed():
    print(s2.marks,"is passed")
else:
    print(s2.marks,"is fail")