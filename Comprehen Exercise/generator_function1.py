def count_up_to(n):
    count = 1
    while count <= n:
        yield f"no is {count}"
        count += 1
    
counting = count_up_to(69)

# print(next(counting))
# print(next(counting))
# print(next(counting))
# print(next(counting))
# print(next(counting))
# print(next(counting))
# print(next(counting))
# print(next(counting))

for number in counting:
    print(number)
        