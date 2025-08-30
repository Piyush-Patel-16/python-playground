def simulate_budget_spending(budget:int,expenses:list):
    result = []
    i = 0
    while i < len(expenses):
        amount = expenses[i]
        if budget >= amount:
            budget = budget - amount
            result.append(f"Spent:{amount}")
            i = i + 1
        else:
            result.append(f"Insufficient budget for: {amount}")
            break
    result.append(f"Remaining Budget: {budget}")
    return result

print(simulate_budget_spending(1_00_000,[5_000,50_000,10_000,20_000]))