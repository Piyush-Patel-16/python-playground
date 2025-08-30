def infinte_chai():
    count=1
    while True:
        yield f"Refil #{count}"
        count+=1
        
refil = infinte_chai()
user2 = infinte_chai()

for _ in range(3):
    print(next(refil))
    
for _ in range(6):
    print(next(user2))