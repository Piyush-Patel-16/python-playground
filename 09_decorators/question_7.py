from functools import wraps

def payment_logger(supershit):
    @wraps(supershit)
    def progress_tracker(*args,**kwargs):

        print("Progressing payment...")
        result  = supershit(*args,**kwargs)
        print("payment done.")

        return result

    return progress_tracker

@payment_logger

def make_payment(amount,method="cash"):
    return f"Paid:{amount} via {method}"

print(make_payment(1_00_000,"Upi"))



