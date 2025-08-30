def infinite_no(n=0):
    while True :
        if n % 2 == 0:
            yield n
            n += 1
        else:
            n += 1
            
even_numbers = infinite_no()

# print(next(even_numbers))
# print(next(even_numbers))
# print(next(even_numbers))
# print(next(even_numbers))
# print(next(even_numbers))
# print(next(even_numbers))
   
   
#   OR

for even in even_numbers:
    print(even)