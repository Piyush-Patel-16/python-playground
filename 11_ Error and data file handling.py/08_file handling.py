file = open("order.txt","w")

try:
    file.write("Masala chai - 2 cups\n")
finally:
    file.close()
    
with open("order.txt","w") as file:
    file.write("Ginger chai - 4 cups\n")
    
# AS SOON AS WE OPEN A FILE A DUNDER GETS EXECUTED file.__enter__()
# AND AS SOON AS WE EXIT THE WITH BLOCK ANOTHER DUNDER GETS EXECUTED file.__exit__()
    