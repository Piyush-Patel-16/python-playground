fruit_basket = {
    "Basket1": ["apple", "banana", "cherry"],
    "Basket2": ["banana", "orange", "grape"],
    "Basket3": ["cherry", "apple", "watermelon"]
}

unique_fruits = {unique for fruits in fruit_basket.values() for unique in fruits}
print(unique_fruits)