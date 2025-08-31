from functools import wraps

def order_logger(func):

    @wraps(func)
    def progress(*args,**kwargs):

        print("Placing your order...")

        result = func(*args,**kwargs)

        print("Order complete.")
        return result
    return progress

@order_logger

def order_food(item,quantity = 'small',add_on = "plain"):
    print(f"""
    Ordered item:{item}
    quantity:{quantity}
    type:{add_on}
""")

order_food('pizza')
