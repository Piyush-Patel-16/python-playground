persons = [] 

while True :
   
    total_amount = input("Enter the total amount/bill or Enter exit to exit:").strip().lower()
    if total_amount == "exit":
        break
    
    
    try:
        total_amount = float(total_amount)
    except ValueError:
        print("Please enter a valid value")
        continue

    try:    
        no_of_friends = int(input("Enter the number of friends:"))
    except ValueError:
        print("Enter a valid input")
        continue
        
    try:
        share = total_amount/no_of_friends
    except ZeroDivisionError:
        print("Division by Zero")
        continue
            
    
    for i in range(no_of_friends):
        
        udhari_wala = input(f"Enter the name of friend/person #{i+1}:")
        persons.append(udhari_wala)
        
    print(f"Total amount/bill:₹{total_amount}")
    print(f"Each Person owes :{share}")
    
    for j in persons:
        print(f"{j} owes you ₹ {share:.2f}")
        
    persons.clear()