from functools import wraps


def require_admin(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role not in "adminAdmin":
            print("Access denied : Admins only")
            # always use explicitly return here 
            # return None
            return None
        else:
            print("Access granted")
        return func(user_role)  # I forgot to write this 
            
    return wrapper

@require_admin
 
def tea_inventory(user_role):
    print("Access granted to tea inventory")
    
tea_inventory("Guest")
tea_inventory("Admin")
tea_inventory("admin")

    