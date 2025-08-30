original = {'a': 10, 'b': 5, 'c': 15}
greater_than_10 = {i : j 
                   for i,j in original.items() 
                   if j > 10}

print(greater_than_10)
