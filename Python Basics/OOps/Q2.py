from typing import override
# Q2. Create a class Employee with attributes name and company_name = "TechCorp".
# Add a class method change_company(cls, new_name) to update the company name for all employees.
# Demonstrate how this change affects all instances.


class Employee:
    company_name = "Techcorp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name

obj1=Employee("Sai")
obj2=Employee("Lokesh")
print(obj1.company_name)
print(obj2.company_name)
obj1.change_company("Tech Spark")
print(obj1.company_name)
print(obj2.company_name)