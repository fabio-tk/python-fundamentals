# Both lists must have the same length.
# If only one gets an append, the pairs become misaligned.

prices = [90000, 100000]
quantities = [0.03, 0.01]
invested_list = []

for i in range(len(prices)):

    invested = prices[i] * quantities[i]
    print(f"Purchase {i+1}: ${invested:,.2f} invested.\n")
    invested_list.append(invested)

print(f"Total in USD for {len(prices)} investments: ${sum(invested_list):,.2f}")
print(f"Total quantity: {sum(quantities):,.8f} coins")

average_buy_price = sum(invested_list)/sum(quantities)

print(f"Average buy price: ${average_buy_price:,.2f}")