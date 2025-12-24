"""Q2. Create a class Employee with attributes name and company_name = "TechCorp".
Add a class method change_company(cls, new_name) to update the company name for all employees.
Demonstrate how this change affects all instances.
"""
class Employee:
    company_name="asdfghjk"
    def __init__(self,name,company_name):
        self.name=name

    @classmethod
    def change(cls,new_name):
        cls.company_name= new_name
e1=Employee("lokesh","tcs")
e2=Employee("sai","tech")
Employee.change("newcompany")
print(Employee.company_name)
print(e1.company_name)