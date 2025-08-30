def check_loyalty_badge(visits: int) -> str:
    # Write your code below this line
    if visits >= 20:
        return f"You have earned a loyalty badge as you have been regular to gym for {visits} days"
    else:
        return f"Keep going! You're doing great."
    
