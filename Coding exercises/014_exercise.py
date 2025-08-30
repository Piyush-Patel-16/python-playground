def create_receipt(buyer_name:str = "Customer",*books:str,**fees:float):
    
    total = 0.0
    receipt = [f"Receipt for {buyer_name}:"]
    
    if books:
        receipt.append("Books Purchased:")
        
        for book in books:
            receipt.append(f"- {book}")
            
    if fees:
        receipt.append("Additional Fees:")
        
        for fee , amount in fees.items():
            receipt.append(f"{fee.title}: {amount}")
             
            total+=amount
            
    receipt.append(f"Total Extra Charges: ${total}")
            
    return "\n".join(receipt) 

create_receipt()      