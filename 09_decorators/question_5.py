from functools import wraps

def simple_logger(func):
    @wraps(func)

    def wrapper(*args,**kwargs):

        print(f"stating:{func.__name__}")
        result = func(*args,**kwargs)
        print(f"Done calling:{func.__name__}")

        return result
    return wrapper

@simple_logger
def task():
    '''Just a simple Working...'''
    print("Working...")

task()
print(task.__name__)
print(task.__doc__)


