def generate_score_report(names: list[str], scores: list[int]) -> list[str]:
    # Write your code below this line
    student_score_result=[]
    
    for i,j in zip(names,scores):
        
        add = f"{i} scored {j} marks"
        
        student_score_result.append(add)
        
    return student_score_result
    
    pass