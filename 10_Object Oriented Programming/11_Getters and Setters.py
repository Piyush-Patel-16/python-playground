# Getters and Setters in Python

class My_class:
    
    def __init__(self,value):
        self._value = value
           
    def show(self):
        print(f"Value is {self._value}")
        
    @property
    def ten_value(self):
        return 10*self._value
    
    @ten_value.setter
    def ten_value(self,new_value):
        self._value = new_value/10
        return 10*self._value
    
obj = My_class(10)
obj.ten_value = 97
print(obj._value)
obj.show()


class Employee:
    
    def __init__(self,name ,salary):
        self.name = name
        self.salary = salary
        
    @property # Getter
    def first_name(self):
        l = self.name.split(" ")
        print(l)
        return l[0]
    
    @first_name.setter # Setter
    def first_name(self,first_name):
        l = self.name.split(" ")
        new_name = f"{first_name} {l[-1]}"
        self.name = new_name
    @property   
    def last_name(self):
        l = self.name.split(" ")
        return l[-1]
    
    @last_name.setter
    def last_name(self,last_name):
        l = self.name.split(" ")
        new_name = f"{l[0]} {last_name}"
        self.name = new_name
    
        
e = Employee("Jack Doe",34555)

# e.projects = 6
# print(e.projects)
# print(e.first_name())
# print(e.last_name())
# e.set_first_name("John")
# print(e.name)

print(e.first_name)
e.first_name = "John"
print(e.name)


# Example_2:

class TeaLeaf:
    def __init__(self,age):
        
        self._age = age
        
    @property
    def age(self):
        return self._age + 2
    
    @age.setter 
    def age(self,new_age):
        if 1<= new_age <=5:
            self._age = new_age
            
        else:
            raise ValueError("Tea leaf age must be between 1 and 5 years")
        
        
leaf = TeaLeaf(2)
print(leaf.age)
leaf.age = 4
print(leaf.age) 
leaf.age = 6
print(leaf.age)     
        