def evaluate_performance(score):
    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Average"
    else:
        return "poor"
    
def generate_performance_report(name,score):
    rating = evaluate_performance(88)
    return  f"{name} has score of 75 and his perfrmance is rated {rating}"

print(evaluate_performance(88))

print(generate_performance_report('Piyush',88))