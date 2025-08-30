# value = 13
# remainder = value%5
# if remainder:
#     print(f"Not divisible , remainder is {remainder}




                    #         USE OF WALRUS
                    
                    
# value = 13
# if (remainder := value % 5):
#     print(f"Not divisible , remainder is {remainder}")
    
# availalbe_sizes = ["small","medium","large"]

# if (requested_size := input("Enter chai cup size: SMALL/MEDIUM/LARGE:").lower()) in availalbe_sizes:
#     print(f"Serving {requested_size} chai ")
# else:
#     print(f"Size is unavailabe --> {requested_size}")
    
    


flavours = ["ginger","lemon","black","tulsi","spice"]

print("Available flavours:",flavours)
while (flavour := input("Choose your flavour:").lower) not in flavours: # tab tak chalega jab tak hum 
    # sahi flavour choose nahi kar lete
    print(f"Sorry,{flavour} is not available")
    
print(f"You choose {flavour} chai") 