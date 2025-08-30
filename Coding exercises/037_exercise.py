fitness_points = 0

def track_weekly_steps(steps:list[int]) -> int:
    
    total_steps = sum(steps)
    
    def apply_step_bonus():
        nonlocal total_steps
        if total_steps > 70_000:
            total_steps += 5_000
            
    apply_step_bonus()
    
    global fitness_points
    fitness_points += total_steps // 1_000
    
    return f"Final step count:{total_steps} , Fitness points:{fitness_points}"

print(track_weekly_steps([10000, 9500, 9800, 10200, 9700, 9400, 10100]))

print(track_weekly_steps([12000, 11000, 10500, 11500, 10800, 11200, 11000]))

