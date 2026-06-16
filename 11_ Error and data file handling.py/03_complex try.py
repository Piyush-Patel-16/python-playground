def serve_chai(ordered_flavour):
    
    flavours = ["masala", "ginger", "Elaichi","matcha"]
    
    
    try:
        
        print(f"Preparing your {ordered_flavour} chai...")
        
        if ordered_flavour.lower() != flavours[0] and ordered_flavour.lower() != flavours[1] and ordered_flavour.lower() != flavours[2] and ordered_flavour.lower() != flavours[3]:
            
            raise ValueError("We do not serve this flavour.")
        
    except ValueError as e:
        print(f"Error: {e}")
        
    else:
        print(f"Here is your {ordered_flavour} chai. Enjoy!")
        
    finally:
        print(f"Thank you for visiting our chai shop!")
        
serve_chai("Masala")



def serve_chai_2(ordered_flavour):
    try:
        print(f"Preparing your {ordered_flavour} chai...")
        
        if ordered_flavour== "unknown":
            raise NameError("The flavor variable is not defined.")
    except NameError as e:
        print(f"Error: {e}")
    else:
        print(f"Here is your {ordered_flavour} chai. Enjoy!")
    finally:
        print(f"Thank you for visiting our chai shop!")

serve_chai_2("unknown")
