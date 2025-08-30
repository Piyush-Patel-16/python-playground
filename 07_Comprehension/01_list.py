menu = [
    "Masla Chai",
    "Iced Lemon Tea",
    "Green Tea",
    "Iced Peach Tea",
    "Ginger Chai"
]

iced_tea  = [tea 
             for tea in menu 
             if "Iced" in tea]

print(iced_tea)

more_than_12 = [my_tea 
                for my_tea in menu 
                if len(my_tea) > 12]

print(more_than_12)

less_than_12 = [my_tea 
                for my_tea in menu 
                if len(my_tea) < 12]

print(less_than_12)