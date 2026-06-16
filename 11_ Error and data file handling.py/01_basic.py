orders = ['masala','ginger']

print(orders[2])  # This will raise an IndexError because there is no index 2 in the list

#key error
menu = {'masala': 150, 'ginger': 100}   
print(menu['lemon'])  # This will raise a KeyError because 'lemon' is not a key in the dictionary

#value error
number = int(input("Enter a number: "))  # If the input is not a valid integer, this will raise a ValueError
print("You entered:", number)

#zero division error
numerator = 10
denominator = 0
result = numerator / denominator  # This will raise a ZeroDivisionError because division by zero is
print("Result:", result) #not allowed

#name error
print(variable)  # This will raise a NameError because 'variable' has not been defined  


