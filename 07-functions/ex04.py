# ex04: function that reads and validates a positive number
def read_positive_number(message):
    while True:
        text_number = input(message).strip()
        if not text_number.replace(".", "", 1).isdigit():
            print("Invalid input. Enter a number greater than zero.")
            continue

        number = float(text_number)
        if number <= 0:
            print("Number must be positive.")
            continue
        return number


price = read_positive_number("Price: ")
quantity = read_positive_number("Quantity: ")

print(f"Price: ${price:,.2f}")
print(f"Quantity: {quantity}")