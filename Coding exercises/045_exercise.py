class Vehicle:
    
    def __init__(self,brand,model):
        
        self.Brand = brand
        self.Model = model
        

# Duplication
class Car_1(Vehicle):
    
    def __init__(self,brand,fuel_type):
        
        self.Brand = brand
        self.fuel_type = fuel_type


# Explicit Call

class Car_2(Vehicle):
    def __init__(self, brand, model,fuel_type):
        
        Vehicle.__init__(self,brand,model)
        self.Fuel_type = fuel_type


# super()

class Car_3(Vehicle):
    def __init__(self, brand, model,fuel_type):
        super().__init__(brand, model)
        self.Fuel_type = fuel_type
        
    