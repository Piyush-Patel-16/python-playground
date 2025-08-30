# to covert a generator to list

# making a generator 

# just an example

gen_for_list = (x*2 for x in range(1,70))

print(gen_for_list)  # start gen
list_of_multiple_of_2 = gen_for_list # assigning it to an variable

print(list(list_of_multiple_of_2))
