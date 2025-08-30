def calculate_fare(distance: float) -> str:
    # Write your code below this line
    
    if distance <= 3:
        return f"Fare is $5.0"
    elif distance <= 8:
        return f"Fare is $10.0"
    elif distance <= 15:
        return f"Fare is $15.0"
    else:
        return f"Ride not available for this distance."

print(calculate_fare(25.0))
