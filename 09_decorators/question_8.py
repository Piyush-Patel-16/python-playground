from functools import wraps

def delivery_status(original_function):
    @wraps(original_function)
    def wrapper(*args,**kwargs):
        print(f"Starting delivery...")
        result = original_function(*args,**kwargs)
        print(f"Done delivery...")
        return result
    return wrapper


@delivery_status

def deliver_package(address,fragile = False):
    print(f"Delivering to {address}")
    if fragile == True:
        print("Handle with care!")

deliver_package("A-64 , Shivangi Vihar ,Kalyanpur,Lucknow", fragile = True)

print(deliver_package.__name__)
print(deliver_package.__doc__)