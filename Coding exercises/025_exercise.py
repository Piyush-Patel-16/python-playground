def check_gym_discount(age: int,sessions_per_month: int) -> str:
    if age > 18:
        if sessions_per_month > 10:
            return "Eligible for discount"
    
        else:
            return "Not eligilbe: Insuffient workout sessions"
    
    else:
        return "Not eligible: Must be 18 or older "
    
print(check_gym_discount(age = 55,sessions_per_month = 25))
    