from functools import wraps

def check_age(func):
    @wraps(func)
    
    def wrapper(name,age):
        
        if age < 18 :
            print(f"-Access denied for {name}. Must be 18 or older-")
            
            return None
            
        else:
            print(f"Access granted to {name}.")
            
            return func(name,age)
        
    return wrapper 

@check_age
def enter_club(name, age):
    print(f"{name} has entered the club.")
    
enter_club("Alice", 17)   # Access denied for Alice. Must be 18 or older.
enter_club("Bob", 20)     # Access granted to Bob. \n Bob has entered the club.


        
        
            
            