foods = []
quantities = []
prices = []
total = 0
length = 70

while True:
    food = input("Enter a food that you want to buy, q to quit:")
    if food.lower() == "q":
        break
    else:
        quantity = int(input(f"Enter the quantity of the {food}:"))
        price = float(input(f"Enter the price of a {food}:$"))
        foods.append(food)
        quantities.append(quantity)
        prices.append(price)

print(f"{'-----Your Shopping Cart-----':^65}")
print("-" * length)
print(f"{'foods':^20} | {'quantities':^20} | {'prices($)':^20}")

for food, quantity, price in zip(foods, quantities, prices):
    print(f"{food:<20} | {quantity:^20} | {price:^20.2f}")
    total += price * quantity

print("-" * length)
print(f"Total cost is:${total}")
