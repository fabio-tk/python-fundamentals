# ex02: function scope and return value
def update_price(price):
    price = price + 100
    return price

price = 500
update_price(price)
print(price)        # 500: return value was discarded

price = update_price(price)
print(price)        # 600: return value was reassigned to price