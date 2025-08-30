def controlled_counter(n=0):
    while True :
        new_value = yield n #waits to recieve a value from .send()
        if new_value is not None:
            n = new_value 
        else:
            n += 1   
counter = controlled_counter() 

print(next(counter))

print(counter.send(None)) #---> 0

counter.send(69)
print(next(counter))    
print(next(counter))    
print(next(counter))    

    