def adding_1(n=0):
    while True:
        new_value = yield n 
        if new_value is not None:
            n = new_value
        else:
            n += 1
    
addition = adding_1()
 
print(next(addition))
print(next(addition))
print(next(addition))
print(next(addition))

print(addition.send(569))
print(next(addition))
print(next(addition))
print(next(addition))

print(addition.send(None))
print(next(addition))
print(next(addition))
print(next(addition))
