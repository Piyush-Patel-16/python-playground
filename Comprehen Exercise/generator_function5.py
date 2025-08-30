def step_counter(n=0):
    while True:
        new_value = yield n
        if new_value is not None:
            n = new_value
        else:
            n +=1000
            
fitness = step_counter()

print(next(fitness))
print(next(fitness))
print(next(fitness))
print(next(fitness))

print(fitness.send(None))
print(next(fitness))
print(next(fitness))
print(next(fitness))

print(fitness.send(4))
print(next(fitness))
print(next(fitness))
print(next(fitness))

print(fitness.send(None))
print(next(fitness))
print(next(fitness))
print(next(fitness))

print(fitness.send(None))
print(next(fitness))
print(next(fitness))
print(next(fitness))
print(next(fitness))


print(fitness.send(6969))
print(next(fitness))
print(next(fitness))
print(next(fitness))
print(next(fitness))


