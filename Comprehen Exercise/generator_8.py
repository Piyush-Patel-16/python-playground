data = ['hello', 5, 3.14, 'world', 8, 'python', 2]

gen_of_type_names = (type(x).__name__ for x in data if isinstance(x, str))

print(list(gen_of_type_names))  # Output: ['str', 'str', 'str']
