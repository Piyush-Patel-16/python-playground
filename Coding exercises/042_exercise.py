class BaseVehicle:
    
    def __init__(self,type_,price):
        
        self.type = type_
        self.price = price
        
    def show_details(self):
        print(f"""Model:{self.type}
Price:{self.price}""")
        
class Car(BaseVehicle):
    
    def add_feature(self):
        print(f"Adding AC,Music System")
        
class ShowRoom:
    car_cls = BaseVehicle
    
    def __init__(self):
        
        self.car = self.car_cls("regular","50000$")
        
    def New_Model(self):
        
        print(f"The latest model:{self.car.type}")
        self.car.show_details()
        
class LuxuryShowroom(ShowRoom):
    car_cls = Car
    
    def __init__(self):
        
        self.new_car = self.car_cls("new model","60000$")
        
    def Latest_Model(self):
        
        print(f'The latest model:{self.new_car.type}')
        self.new_car.show_details()
        self.new_car.add_feature()
        
S_R = ShowRoom() 
L_S_R = LuxuryShowroom()
 
       
S_R.New_Model()
L_S_R.Latest_Model()
        