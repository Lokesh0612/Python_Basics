class Employee:
    company_name="Tech"
    increment=0.3
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def update_salary(self):
        self.salary=self.salary*self.increment
    @classmethod
    def dispcomp(cls):
        return