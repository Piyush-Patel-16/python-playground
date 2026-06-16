class Student:
    def __init__(self,name):
        self.name = name
    
    @property 
    def email(self):
        l = self.name.split()
        return f"{l[0]}.{l[-1]}@university.com"
    
    @property
    def first_name(self):
        l = self.name.split()
        return l[0]
    
    @first_name.setter
    def first_name(self,first_name):
        l = self.name.split()
        new_name = f"{first_name} {l[-1]}"
        self.name = new_name
        
    @property
    def last_name(self):
        l = self.name.split()
        return l[-1]
    
    @last_name.setter
    def last_name(self,last_name):
        l = self.name.split()
        new_name = f"{l[0]} {last_name}"
        self.name = new_name
        
    @property
    def full_name(self):
        return self.name
        
# Example usage:
s = Student("Alice Johnson")
print(s.first_name)  # Alice
print(s.last_name)   # Johnson
print(s.email)       # alice.johnson@university.com

s.first_name = "Alicia"
print(s.full_name)   # Alicia Johnson
print(s.email)       # alicia.johnson@university.com
    
        