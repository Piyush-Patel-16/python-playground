def generate_summary(member_name:str = "Member",*classes:str,**fees:float):
    
    total = 0.0
    summary = [f'Membership Summary for {member_name}']
    
    if classes:
        summary.append(f"Enrolled Classes:")
        for i in classes:
            summary.append(f"- {i}")
            
    if fees:
        summary.append(f"Fees Breakdown:")
        for fee , amount in fees.items():
            summary.append(f"{fee.title()}: {amount}")
            
            total = total + amount
    summary.append(f"Total Amount Payable: ${total}")
    
    return "\n".join(summary)