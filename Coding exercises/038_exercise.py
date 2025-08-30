def token_dispenser(start: int = 1):
    token = start
        
    try:
        while True:
            reset_value = yield token
            if reset_value is not None:
                token = reset_value
            else:
                token += 1
    except GeneratorExit:
        
        print("Dispenser closed.")