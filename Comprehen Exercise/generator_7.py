import math
numbers = [3, 7, 2, 8, 10, 1]
gen_sqrt = (math.sqrt(x) for x in numbers if x % 2 == 0)
print(gen_sqrt)
squares = list(gen_sqrt)
print(squares)

