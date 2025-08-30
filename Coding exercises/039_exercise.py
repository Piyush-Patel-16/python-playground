def invoice_number(start=5_000):
    try:
        while True:
            new_start = yield start
            if new_start is not None:
                start = new_start
            else:
                start += 1
                
    except GeneratorExit:
        print("Invoice generator shut down")
        raise