order_amt=float(input("enter the order amount:"))
print(f"order amount:{order_amt}")

delivery_fee = 0 if order_amt > 300 else 30

print(f"Delivery fee is: {delivery_fee}")

print(f"total amount of order is:{order_amt+delivery_fee}")



