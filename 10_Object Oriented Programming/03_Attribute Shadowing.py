class Chai:
    temprature = "Hot"
    strength = "Strong"
    
cutting = Chai()

print(cutting.temprature)

print(f"Before changing the tempratur : {cutting.temprature}")

cutting.temprature = "Mild" # changed the value of the temprature in Object cutting from "hot" to "Mild"

print(f"Direct look into the Class: {Chai.temprature}") # Change will not be reflected in the original class
print(f"After changing the temprature :{cutting.temprature}")

del cutting.temprature # Now here we have deleted the attribute temprature from the class cutting so attribute temprature will refer to temprature attribute from class Chai

print(cutting.temprature)

cutting.cup = "Small" # here we have created a new variable in the object cutting and assigned it a value of small

print(f"Cup size: {cutting.cup}")
del cutting.cup

# print(cutting.cup) will raise an error as the cup attribute has no attribute in Class Chai to fall back to.

