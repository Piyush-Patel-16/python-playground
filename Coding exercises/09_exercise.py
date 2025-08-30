def multiplication_table(number: int) -> list[str]:
    # Write your code below this line
    
    list1=[]
    
    for i in range(1,11):
        
        add = f"{number} x {i} = {number*i}"
        
        list1.append(add)
        
    return list1
        
    pass
