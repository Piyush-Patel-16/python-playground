class BaseCoffee:
    def __init__(self,type_):
        self.type = type_
    def prepare(self):
        print(f"Preparing coffee:{self.type}")
        
class ColdCoffee(BaseCoffee):
    def add_ice(self):
        print("Adding ice in the coffee")
    
class CoffeeShop:
        coffee_cls = BaseCoffee
        
        def __init__(self):
            self.new_coffee = self.coffee_cls("Regular")
        def serve(self):
            print(f"Preparing coffee:{self.new_coffee.type}")
            self.new_coffee.prepare()
            
class PremiumCoffeeShop(CoffeeShop):
    coffee_cls = ColdCoffee
    def __init__(self):
        super().__init__()
        
    def serve(self):
        print(f"Preparing coffee:{self.new_coffee.type}")
        self.new_coffee.prepare()
        self.new_coffee.add_ice()
        
        
CF_Sh = CoffeeShop()
PR_CF_Sh = PremiumCoffeeShop()

CF_Sh.serve()
PR_CF_Sh.serve()
    
        