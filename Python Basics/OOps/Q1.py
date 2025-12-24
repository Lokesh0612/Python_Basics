# Q1. Create a class Student with instance attributes name and marks.
# Add an instance method is_passed() that returns True if marks > 40.
# Then create 2 student objects and print whether each has passed or failed.
from Corepython.p1 import Student


class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        if self.marks>=40:
            return True
        return False
std1=Student("lokesh",9)
std2=Student("srikanth",90)
print(std1.is_passed())
print(std2.is_passed())
if std1.is_passed():
    print(std1.name,"passed")
else:
    print(std1.name,"fail")
if std2.is_passed():
    print(std2.name,"passed")
else:
    print(std2.name,"fail")























#
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def is_passed(self):
#         if self.marks>40:
#             return True
#         else:
#             return False
#     def passprint(self):
#         if self.is_passed():
#             print(f"{self.name} is pass")
#         else:
#             print(f"{self.name} is fail")
# std1=Student("lokesh",39)
# std2=Student("Aishuu",75)
#
# std1.passprint()
# std2.passprint()

#
# student1=Student("lokesh",100)
# student2=Student("Aishu",100)
# if student1.is_passed():
#     print("Lokesh is Passed.")
# else:
#     print("Lokesh is not Passed.")
# if student2.is_passed():
#     print("Aishuu is Passed.")
# else:
#     print("Aishuu is not Passed.")
#
