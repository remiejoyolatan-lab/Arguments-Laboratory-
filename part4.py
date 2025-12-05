def order_drink(drink, size="medium", iced=False):
    if iced:
        ice_text = "iced"
    else:
        ice_text = "hot"
    return f"Your order: {size} {ice_text} {drink}"

print(order_drink("milk"))
print(order_drink("coffee", size="large"))
print(order_drink("tea", size="small", iced=True))
