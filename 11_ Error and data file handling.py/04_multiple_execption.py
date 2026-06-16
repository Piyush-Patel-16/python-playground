#def process_order(item , quantity):
    
 #price = {"masala":20,
  #               "ginger":25,
   #              "Elaichi":30
    #             }[item]
     #   qty = int(quantity)
        
      #  cost = price * qty
        
       # print(f"Total cost is {cost}")
        
    #except KeyError:
     #   print("Item not found in the price list.")
        
    #except TypeError:
     #   print("Quantity must be a number.")
        
#process_order("masala", 3)      # Valid case

#process_order("curry", 2)       # KeyError case

#process_order("ginger", "two")  # TypeError case



# CORRECTED VERSION:

def process_order(item , quantity):
    
    try:
        price = {"masala":20,
                 "ginger":25,
                 "Elaichi":30
                 }[item]
        
        qty = int(quantity)
        
        cost = price * qty
        
        print(f"Total cost is {cost}")
        
    except KeyError:
        print("Item not found in the price list.")
        
    except ValueError:
        print("Quantity must be a number.")
        
process_order("masala", 3)      # Valid case

process_order("curry", 2)       # KeyError case

process_order("ginger", "two")  # ValueError case