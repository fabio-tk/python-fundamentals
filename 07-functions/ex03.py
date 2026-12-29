# ex03: function with a default parameter to calculate a trading fee
def calculate_fee(amount, fee_percent=0.1):  # Keyword argument
    return amount * fee_percent / 100

fee = calculate_fee(2700)
print(f"Trading fee (default 0.1%): ${fee:,.2f}")

fee = calculate_fee(2700, 0.5)
print(f"Trading fee (0.5%): ${fee:,.2f}")