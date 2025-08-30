def calculate_grade(score:int):
    
    if score >=90:
        return "A"
        
    elif score >=75:
        return "B"
        
    elif score >=60:
        return "C"
        
    elif score >=40:
        return "D"
    
    else:
        return "F"
        
def generate_student_report(name:str,score:int):
    
    return f"{name} has scored {score} and received grade {calculate_grade(score)}"

print(generate_student_report("Saksham",76))
print(generate_student_report("Waqar",80))
    

    
    
