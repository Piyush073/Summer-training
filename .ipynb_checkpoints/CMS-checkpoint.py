# Cafe Management System

menu = {
    "Coffee": 50,
    "Tea": 20,
    "Sandwich": 80,
    "Burger": 120,
    "Pizza": 200,
    "Noddles": 150,
    "Samosa": 25
}

total_bill = 0

print("===== Welcome to Cafe =====")
print("Menu:")
for item, price in menu.items():
    print(f"{item}: ₹{price}")

while True:
    item = input("\nEnter item name: ")

    if item in menu:
        qty = int(input("Enter quantity: "))
        cost = menu[item] * qty
        total_bill += cost
        print(f"{qty} {item}(s) added. Cost = ₹{cost}")
    else:
        print("Item not available!")

    choice = input("Do you want to order more? (yes/no): ").lower()
    if choice != "yes":
        break

print("\n===== BILL =====")
print(f"Total Amount = ₹{total_bill}")
print("Thank you for visiting!")