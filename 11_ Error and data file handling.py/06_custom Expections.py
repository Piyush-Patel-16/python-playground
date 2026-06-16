class OutOfIngredientsError(Exception):
    pass

def make_chai(milk,sugar):
    if milk == 0 or sugar == 0:
        raise OutOfIngredientsError("Cannot make chai: Out of ingredients!")
    print(f"chai is ready with {milk} ml milk and {sugar} gm sugar")
    

make_chai(0,1)
