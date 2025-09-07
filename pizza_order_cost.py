#Pizza Prices/input for size
pizza_size = {
    "small": 8,
    "large": 12
}

size = input("Enter pizza size (small/large): ")
base_price = pizza_size[size] #fetching price from dictionary

#additinal topping price/input for topping
topping_price = 1
toppings = int(input("Enter number of toppings: "))

#Miles fee extra beyond 5 miles.
distance = float(input("Enter delivery distance in miles: "))
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

#total cost calculation
subtotal = base_price + (topping_price * toppings) + delivery_fee
print(f"subtotal: ${subtotal:.2f}")