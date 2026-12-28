# Both lists must have the same length.
# If only one gets an append, the pairs become misaligned.
prices = []
quantities = []

invested_list = []

print("Enter the buy price and quantity for each purchase.\n"
      "Type 'done' as the price to finish.")

while True:
    text_price = input("Buy price: $").strip().upper()
    if text_price == "DONE":
        print("Purchases finished.\n")
        break

    if not text_price.replace(".", "", 1).isdigit():
        print("Invalid input. Price must be a number greater than zero.")
        continue

    price = float(text_price)
    if price <= 0:
        print("Price must be positive.")
        continue

    text_quantity = input("Quantity: ").strip()

    if not text_quantity.replace(".", "", 1).isdigit():
        print("Invalid input. Quantity must be a number greater than zero.\n"
        "Enter this purchase again, or type 'done' as the price to finish.")
        continue

    quantity = float(text_quantity)
    if quantity <= 0:
        print("Quantity must be positive. Please enter this purchase again.")
        continue

    prices.append(price)
    quantities.append(quantity)

if len(quantities) == 0:
    print("No purchases recorded.")
else:
    for i in range(len(prices)):
        invested = prices[i] * quantities[i]
        print(f"Purchase {i + 1}: ${invested:,.2f} invested.")
        invested_list.append(invested)

    total_quantity = sum(quantities)
    total_invested = sum(invested_list)

    print(f"Total in USD for {len(prices)} investments: ${total_invested:,.2f}")
    print(f"Total quantity: {total_quantity:,.8f} coins")

    average_buy_price = total_invested / total_quantity

    print(f"Average buy price: ${average_buy_price:,.2f}")

    while True:
        input_current_price = input("Enter the current price: $").strip()

        if not input_current_price.replace(".", "", 1).isdigit():
            print("Invalid input. Current price must be a number greater than zero.")
            continue

        current_price = float(input_current_price)
        if current_price <= 0:
            print("Current price must be positive.")
            continue
        break

    while True:
        input_fee_percent = input("Enter the trading fee (%): ").strip()

        if not input_fee_percent.replace(".", "", 1).isdigit():
            print("Invalid input. The trading fee (%) must be a number: zero or greater.")
            continue

        fee_percent = float(input_fee_percent)  # Shown to the user (%)
        if fee_percent >= 100:
            print("Invalid input. The trading fee must be less than 100%.")
            continue
        break

    fee_rate = fee_percent / 100  # Used in math (10% = 0.10)
    total_cost = total_invested * (1 + fee_rate)

    current_total = total_quantity * current_price
    net_revenue = current_total * (1 - fee_rate)

    pnl = net_revenue - total_cost
    pnl_percentage = pnl / total_cost * 100

    purchase_returns = []
    for i in range(len(prices)):
        price_delta = current_price - prices[i]
        purchase_return = price_delta / prices[i] * 100
        purchase_returns.append(purchase_return)

    best_return = max(purchase_returns)
    best_position = purchase_returns.index(best_return)

    # At break-even, net_revenue = total_cost, hence:
    break_even_price = total_cost / ((1 - fee_rate) * total_quantity)

    print("\n=== Investment results ===\n")

    print(f"Total invested:   ${total_invested:,.2f}")
    print(f"Value today:      ${current_total:,.2f}")
    print()
    print(f"Trading fee (%):  {fee_percent}%")
    print(f"Total cost:       ${total_cost:,.2f}")
    print(f"Net revenue:      ${net_revenue:,.2f}")
    print()

    for i in range(len(purchase_returns)):
        print(f"Purchase {i + 1} return: {purchase_returns[i]:+,.2f}%")

    print(f"Best return: {best_return:+,.2f}% on purchase {best_position + 1}.")
    print(f"Break-even price: ${break_even_price:,.2f}")
    print()

    if round(pnl, 2) == 0:
        print("PNL:             $0.00")
        print("Final result:    NEUTRAL")
    elif pnl > 0:
        print(f"PNL:            +${pnl:,.2f}")
        print(f"PNL (%):        {pnl_percentage:+,.2f}%")
        print("Final result:    PROFIT")
    else:
        print(f"PNL:            -${abs(pnl):,.2f}")
        print(f"PNL (%):        {pnl_percentage:+,.2f}%")
        print("Final result:    LOSS")