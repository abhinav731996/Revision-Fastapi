# Q3. Type Hints
# Ek function banao:
# calculate_bonus(salary: float, percentage: float) -> float



# Example:
# calculate_bonus(50000, 10)



# Expected output:
# 5000

def calculate_bonus(salary: float, percentage: float) -> float:
    bonus = salary / percentage
    return bonus

total_bonus = calculate_bonus(50000,10)

print(total_bonus)