
menu = {
    "Burger": 500,
    "Pizza": 1500,
    "Fries": 100,
    "Sandwich": 200,
    "Cold Drink": 150
}

total = 0
orders = []



while True:

    print("\n===== FOOD MENU =====")

    for food, price in menu.items():
        print(food, "- Rs.", price)

    food = input("\nEnter food name (done to exit): ").strip().title()

    if food == "Done":
        break

    if food not in menu:
        print("Food not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Invalid quantity!")
            continue
    except ValueError:
        print("Enter a valid number!")
        continue

    bill = menu[food] * quantity
    total += bill
    orders.append((food, quantity, bill))

    print("Item Bill: Rs.", bill)

print("\n===== FINAL RECEIPT =====")

for food, quantity, bill in orders:
    print(food, quantity, "Rs.", bill)

print("-------------------------")
print("Total Bill: Rs.", total)
print("Thank you for ordering!")
