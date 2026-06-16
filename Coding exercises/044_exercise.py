class BasePizza:
    
    def __init__(self,flavour):
        self.flavour = flavour
        
    def preparing(self):
        print(f"Preparing {self.flavour} pizza")
        
class SpicyPizza(BasePizza):
    
    def add_spices(self):
        print("Adding chilli flakes and extra spices")
        
class PizzaShop:
    
    pizza_cls = BasePizza
    
    def __init__(self):
        self.pizza_cls = self.pizza_cls("Margherita")
        
    def serve(self):
        
        self.pizza_cls.preparing()
        print(f"Serving pizza:{self.pizza_cls.flavour}")
        
class PremiumPizzaShop(PizzaShop):
    
    pizza_cls = SpicyPizza
    
    def __init__(self):
        self.pizza_cls = self.pizza_cls("Farm House")
        
    def serve(self):
        
        self.pizza_cls.preparing()
        self.pizza_cls.add_spices()
        
        print(f"Serving {self.pizza_cls.flavour}")
        
N_Pizza = PizzaShop()
S_Pizza = PremiumPizzaShop()

N_Pizza.serve()
S_Pizza.serve()