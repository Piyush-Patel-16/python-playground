def smart_odd_generator(n=1):
    try:
        # ensuring starting number is an odd number
        if n % 2 == 0:
            n +=1
        while True:
            new_value = yield n
            
            if new_value is not None:
                n = new_value
                if n % 2 == 0:
                    n += 1
            else:
                n += 2 # skip to next even number
                
    except GeneratorExit:
        print("Generator closed. Cleanup complete!")
        raise


gen = smart_odd_generator()

print(next(gen))         # 1
print(next(gen))         # 3
print(next(gen))         # 5

print(gen.send(20))      # 21 (adjusted from even to next odd)
print(next(gen))         # 23

print(gen.send(99))      # 99 (already odd)
print(next(gen))         # 101

gen.close()              # Should print cleanup message
