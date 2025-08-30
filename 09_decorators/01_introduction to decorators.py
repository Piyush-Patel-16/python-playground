from functools import wraps # to preserve meta data

def my_deco(func):
    # func will be a function because what we pass in deorator function is a function
    
    @wraps(func) # syntax 
    
    def wrapper():
        print("before funtion runs")
        func()
        print("after funtion runs")
    return wrapper


@my_deco
def greet():
    print("hello from deco class from chaicode")
    
greet()
print(greet.__name__)
 