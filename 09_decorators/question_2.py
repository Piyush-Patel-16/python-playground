from functools import wraps

def announce(func):
    
    @wraps(func)
    def wrapper():
        print("Starting the function")
        func()
        print("Function has ended")
        
    return wrapper

@announce
def greet():
    print("Greetings!")
greet()

print(greet.__name__)