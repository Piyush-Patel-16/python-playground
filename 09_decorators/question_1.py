from functools import wraps
def decorator(func):
    @wraps(func)
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper
        
@decorator        
def hello_world():
    print("hello world")
    
hello_world()

print(hello_world.__name__)