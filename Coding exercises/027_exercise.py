def get_rental_price(vehicle:str):
    vehicle = vehicle.lower()
    match vehicle:
        case "car":
            return f"Rental: $50/day"
        case "bike":
            return f"Rental: $20/day"
        case "scooter":
            return f"Rental: $15/day"
        case "van":
            return f"Rental: $60/day"
        case _:
            return f"Vehicle not available"
        
print(get_rental_price("Cycle"))
        
    