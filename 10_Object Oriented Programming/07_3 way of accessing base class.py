# 3 ways of Accessing base class

# 1 Code Duplication 
# 2 Explicit Call
# 3 Super()

class Chai:
    
    def __init__(self,type_,strength):
        self.type = type_
        self.stg = strength
  
  
# Code Duplication

      
# class GingerChai(Chai):
    
    
    # def __init__(self, type_, strength,spice_lvl):
    #     self.type = type_
    #     self.stg = strength
    #     self.spice_lvl = spice_lvl
 
 
# Explicit Call   


# class GingerChai(Chai):
#     def __init__(self, type_, strength,spice_lvl):
#         Chai.__init__(self,type_,strength)
#         self.spice_lvl = spice_lvl


# Super()  Best Method:


class GingerChai(Chai):
    def __init__(self, type_, strength,spice_lvl):
        super().__init__(type_, strength)
        self.spice_lvl = spice_lvl
        
# ka use inheritance mein hota hai. Jab subclass (jaise GingerChai) parent class (jaise Chai) ke methods ya constructor ko call karna chahta hai, tab super() ka use karte hai
        
# super() parent class ke methods ko access karne ka shortcut hai, bina class ka naam likhe. Isse code clean aur maintainable rehta hai.


        
        
        
        
        

    
        
        