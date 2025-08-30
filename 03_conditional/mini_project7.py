# This function will be tested automatically. 
# Do not change the function name or parameter type.


# def verify_age(age_str: str) -> str:

#     # Write your code here
#     int(age_str)
    
#     return "Access Granted" if age_str >= 18 else "Access Denied"
    
    
#     pass
# this code was wrong was you did not store age_str into a variable after converting it into a integer


def verify_age(age_str: str) -> str:
    
    age = int(age_str)
    
    return "Access Granted" if age >= 18 else "Access Denied"
    
    
    pass

# This one is correct
