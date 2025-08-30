def square_generator(arg:int):
    squares = []
    for i in range(1,arg+1):
        squares.append(f"{i} squared = {i*i}")
        
    return squares


print(square_generator(99))
    