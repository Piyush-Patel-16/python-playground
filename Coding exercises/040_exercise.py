def queue_number(start = 1001):
    try:
        while True:
            new_start = yield start
            if new_start is not None:
                start = new_start
            else:
                start += 1
    except GeneratorExit:
        print("Queue closed for the day.")
        raise 
    
    
q = queue_number()

print(next(q))        # 1001
print(next(q))        # 1002
print(q.send(2000))   # 2000
print(next(q))        # 2001

q.close()             # Prints: Queue closed for the day.
