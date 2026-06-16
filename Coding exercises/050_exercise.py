class BankAccount:
    
    def __init__(self,account_holder):
        self.name = account_holder
        
    @property
    def first_name(self):
        l = self.name.split()
        return l[0]
    
    @first_name.setter 
    def first_name(self,new_first_name):
        l = self.name.split()
        new_name = f"{new_first_name} {l[-1]}"
        self.name = new_name
        
    @property
    def last_name(self):
        l = self.name.split()
        return l[-1]
    
    @last_name.setter 
    def last_name(self,new_last_name):
        l = self.name.split()
        new_name = f"{l[0]} {new_last_name}"
        self.name = new_name
        
    @property
    def account_holder(self):
        return self.name
    
    @property
    def full_name(self):
        return self.name
    
acc = BankAccount("John Smith")
print(acc.first_name)
print(acc.last_name)

acc.last_name = "Doe"
print(acc.account_holder)
print(acc.full_name)

