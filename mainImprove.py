shoppingCart = []
total = 0
length = 70

while True:
    item = input("Enter a item that you want to buy, q to quit:")
    if item.lower() == "q":
        break
    else:
        quantity = int(input(f"Enter the quantity of the {item}:"))
        price = float(input(f"Enter the price of a {item}:$"))
        shoppingCart.append(
            {"itemName": item, "itemQuantity": quantity, "itemPrice": price}
        )

print(f"{'-----Your Shopping Cart-----':^65}")
print("-" * length)
print(f"{'index':^5} | {'foods':^20} | {'quantities':^20} | {'prices($)':^20}")
print("-" * length)

# [{a},{b},{c}...]
for index, product in enumerate(shoppingCart):
    print(
        f"{(index + 1):^5} | {product.get('itemName'):<20} | {product.get('itemQuantity'):^20} | {product.get('itemPrice'):^20.2f}"
    )
    total += product.get("itemQuantity") * product.get("itemPrice")

print("-" * length)
print(f"Total cost is:${total}")
