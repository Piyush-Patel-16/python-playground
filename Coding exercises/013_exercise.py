loyalty_points = 0

def process_transactions(transactions:list[int]):
    
    total = 0
    
    for i in transactions:
        total = total + i
    
    def apply_bonus():
        
        nonlocal total
        if total > 1_000:
            total = total + 50
        else:
            nonlocal total
            total = total
    apply_bonus()
    
    global loyalty_points
    
    loyalty_points+= total // 100
    
    return total
    
            
            
        
        