# namespace this namespace topic init self is pretty in depth

class Chai:
    origin = "India"
    
print(Chai.origin) 
# accessing class Chai and at the same time accessing the value of the variable origin in class Chai.
# when varibales goes inside a class we refer to them as "properties".

Chai.is_hot = True 
# Here we are adding a new property to the class Chai which is is_hot
print(Chai.is_hot)


print()
print()

"""
Creating Objets from class Chai
"""

masala = Chai()
print(f"Masala: {masala.origin}")
print(f"Masala: {masala.is_hot}")

masala.is_hot = False
# here we have changed the value of is_hot in class Masala, But Will it reflect in Class Chai.

print()
print()

print(f"Class: {Chai.is_hot}") # No the change will not be reflected the class Chai.

print(f"Masala: {masala.is_hot}") # But change will be reflected in the Class masala.
masala.flavour = "Masala" # Adding a new property to object masala which is flavour

print()

print(masala.flavour) # But this property doesn't exist in the class.
