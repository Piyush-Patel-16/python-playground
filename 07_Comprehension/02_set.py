favourite_chais = [
    "Masala","Ginger","Cardamom","Cinnamon","Elaichi","Green","Masala","Lemon","Green"
]

# whenever there is a idea of unique we use sets

unique_tea = {chai for chai in favourite_chais}
unique_tea2 = {chai for chai in favourite_chais if len(chai)<8}

print(unique_tea)
print(unique_tea2)

recipes = {
    "Masala Chai":["ginger","cardamom","clove"],
    "Elaichi Chai":["ginger","milk","elaichi"],
    "Spicy Chai":["ginger","black pepper","clove"]
}

unique_spices = {spice 
                 for ingredients in recipes.values() 
                 for spice in ingredients}

print(unique_spices)