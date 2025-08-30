def even_number_generator(n=0):
    try:
        if n % 2 != 0:
            n += 1
        
        while True:
            new_value = yield n
            
            if new_value is not None:
                
                n = new_value
                if n % 2 != 0:
                    n += 1 
            else:
                n += 2 
    except GeneratorExit:
        print("Cleaning up!")
        raise

gen = even_number_generator()

print(next(gen))            
print(next(gen))           
print(next(gen))           

print(gen.send(69))         
print(next(gen))            
print(next(gen))            

print(gen.send(None))      
print(next(gen))            

gen.close()                 
