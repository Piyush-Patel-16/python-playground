orders = ['masala','ginger']
chai_menu = {'masala': 150, 'ginger': 100}

try:
    chai_menu['lemon']  # This will raise a KeyError because 'lemon' is not a key in the dictionary

except KeyError:
    print("Key not found in menu")
    
print("Hello chai coders")
# this part of code will not be executed due to the error above