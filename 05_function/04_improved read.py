def calculate_bill(cups = 1,price_per_cup = 10):
    
    total_bill = cups*price_per_cup
    return total_bill

order_01=calculate_bill(89,10)
print(order_01)

order_02=calculate_bill(69,10)
print(order_02)

order_03=calculate_bill(78,10)
print(order_03)

order_04=calculate_bill()
print(order_04)

print(f"Order for table 3 : {calculate_bill(20,10)} ")