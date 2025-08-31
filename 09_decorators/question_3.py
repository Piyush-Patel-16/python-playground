#Nahi ho paya hai

from functools import wraps
def measure_time(function):
    import time
    @wraps(function)
    def wrapper(*args,**kwargs):
        print(f"Calling function:{function.__name__}")
        start_time = time.time()
        result = function(*args,**kwargs)
        end_time = time.time()
        print(f"Function {function.__name__} took {end_time - start_time} seconds to execute")
        return result
    return wrapper

@measure_time
def compute_square(n):
    return n * n

print(compute_square(5))    
print(compute_square.__name__)
print(compute_square(10))       
print(compute_square.__name__)

print(compute_square(15))
print(compute_square.__name__)


    