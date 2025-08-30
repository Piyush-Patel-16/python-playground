def infinite_counter(n):
    while True:
        yield n
        n += 1
        
infinite_counting = infinite_counter(50)

for ullu in infinite_counting: # and this will keep on running till my system crashes.
    print(ullu)