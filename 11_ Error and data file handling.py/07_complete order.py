class InvalidChaiError(Exception):
    pass 

def bill(flavor,cups):
    menu = {'masala':20,'ginger':25,'cardamom':30}
    
    try:
        
        if flavor not in menu:
            raise InvalidChaiError(f"Invalid chai flavor: {flavor}")
        if not isinstance(cups,int):
            raise TypeError("Cups must be an integer")
        
        total = menu[flavor] * cups
        print(f"Your bill for {cups} cups of {flavor} chai is: Rs.{total}")
        
    except Exception as e:
        print(f"Error: {e}")
        
    finally:
        print(f"Thank you for visiting our chai shop!")
        
bill('vanilla',3)
bill('masala',2)
bill('cardamom',1)