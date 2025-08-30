def pure(cups):
    return cups*10 # does't alter any variable(ingredient globally)

total_chai = 0

# not recommended

def impure_chai(cups):
    global total_chai
    total_chai += cups 
    # But in this case this alter variable globally
    # we don't want to change any variable globally as they can eventually lead to complications