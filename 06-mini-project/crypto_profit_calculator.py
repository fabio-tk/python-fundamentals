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

    print(f"Total in USD for {len(prices)} investments: ${sum(invested_list):,.2f}")
    print(f"Total quantity: {sum(quantities):,.8f} coins")

    average_buy_price = sum(invested_list) / sum(quantities)

    print(f"Average buy price: ${average_buy_price:,.2f}")