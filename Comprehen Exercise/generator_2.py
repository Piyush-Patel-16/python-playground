gen = (x * 2 for x in range(3))

print(gen)

multiple_of_2 = gen

print(next(multiple_of_2))
print(next(multiple_of_2))
print(next(multiple_of_2))