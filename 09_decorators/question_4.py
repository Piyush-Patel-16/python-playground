from functools import wraps
def greet_decorator(func):
    @wraps(func)
    def hello_and_good_bye(*args,**kwargs):
        print(f"Hello")

        result = func(*args,**kwargs)

        if args:

            print(f"good bye {args[0]}")

        else:
            print(f"good bye")

        return result
    return hello_and_good_bye

@greet_decorator

def greet(name,age):
    '''This a greeting function'''
    print(f'My name is {name} and I am {age} years old')

greet('Ashish',22)
print(greet.__name__)
print(greet.__doc__)

