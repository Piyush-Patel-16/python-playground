gen = (x*x for x in range(5))
print(gen) # <generator object ...>

gen2 = list(gen)
print(gen2)

for val in gen:
    print(val)
    

