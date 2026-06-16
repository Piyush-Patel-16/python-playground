class ChaiOrder:
    def __init__(self , type_ , size): #initiate a object for it, we are creating a constructor via init.
        # we have written type_ because type is a function in python.
        self.type = type_
        self.size = size
        
    def summary(self):
        return f"{self.size}ml of {self.type} chai."
        
order_1 = ChaiOrder("Masala",200)
print(order_1.summary())

order_2 = ChaiOrder("Ginger",220)
print(order_2.summary())