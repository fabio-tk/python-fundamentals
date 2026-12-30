# ex05: average price and break-even price functions
def calculate_average_price(prices, quantities):
    if not prices:  # No purchases: nothing to average
        return None

    if len(prices) != len(quantities):
        return None

    total_invested = 0
    for i in range(len(prices)):
        invested = prices[i] * quantities[i]
        total_invested += invested

    total_quantity = sum(quantities)
    average_buy_price = total_invested / total_quantity

    return average_buy_price


def calculate_break_even(prices, quantities, fee_percent):
    average_price = calculate_average_price(prices, quantities)
    if average_price is None:
        return None

    fee_rate = fee_percent / 100
    break_even_price = average_price * (1 + fee_rate) / (1 - fee_rate)
    return break_even_price


prices = [90000, 100000]
quantities = [0.03, 0.01]
fee_percent = 0.1

average_price = calculate_average_price(prices, quantities)
break_even_price = calculate_break_even(prices, quantities, fee_percent)

if average_price is None:
    print("No valid purchases to calculate.")
else:
    print(f"Average price:    ${average_price:,.2f}")
    print(f"Break-even price: ${break_even_price:,.2f}")