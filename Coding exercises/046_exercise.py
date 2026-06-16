class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary


# Code Duplication
        
class Manager_1(Employee):
    def __init__(self, name, salary,dept):
        self.department = dept
        self.name = name
        self.salary = salary


# Explicit Call
     
class Manager_2(Employee):
    def __init__(self, name, salary,dept):
        Employee.__init__(self, name, salary)
        self.department = dept


# Super()

class Manager_3(Employee):
    def __init__(self, name, salary,dept):
        super().__init__(name, salary)
        self.department = dept

