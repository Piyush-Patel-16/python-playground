# def add_vat(price,vat_rate = 0.1):
#     return price + (price*vat_rate)

# print(f"Bill for table 3 : {add_vat(1000,0.2)}")
# print(f"Bill for table 4 : {add_vat(250,0.5)}")
# print(f"Bill for table 3 : {add_vat(325)}")
# print(f"Bill for table 3 : {add_vat(489,0.3)}")


def add_vat(price,vat_rate):
    return price * (100 + vat_rate)/100

orders = [100,50,60,15,26,280]

for order in orders:
    final_amount = add_vat(order,10)
    print(f"Original amount :{order} . Fianl amount with VAT:{final_amount}")
    