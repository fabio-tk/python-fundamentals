# ex01: function that returns the total value of a purchase
def calculate_total(price, quantity):
    return price * quantity

cost1 = calculate_total(90000, 0.03)
cost2 = calculate_total(100000, 0.01)
total_invested = cost1 + cost2
print(total_invested) # 3700.0