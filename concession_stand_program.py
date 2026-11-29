
menu = { "burger": 40.86,
         "chips": 30.23,
         "dorritos": 17.73,
         "donuts": 25.44,
         "pizza": 89.70,
         "oreo": 57.50,
         "sandwich": 45.83,
         "milk tart": 20.79,
         "beef Pie": 35.99,
         "cheese curls": 20.28,
         "chocolate chips": 30.46 }

print("========== MENU ============")
cart = []
total = 0

for key, value in menu.items():
    print(f"{key:10}: {value:.2f} ")
print("============================")

while True:
    food = input("Select an item (c to checkout): ").lower()
    if food == "c":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("========== YOUR ORDER ============")
for food in cart:
    total += menu.get(food)
    print(food)

print(f"Your total is: R{total:.2f}")