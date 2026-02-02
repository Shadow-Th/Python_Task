import math
itemslist = {"Onion": 0.99, "Apple": 1.49, "Bread": 2.49, "Milk": 3.19, "Eggs": 2.99}
TAX_RATE = 0.08
price = 0.0
tt_price = 0.0
while True:
    user_input = input("Enter items to buy: ").strip().title()
    if user_input == ["/"]:
        break
    if user_input in itemslist:
        item_price = itemslist[user_input] 
        qty = int(input("Enter quantity: "))
        if qty < 1:
            print("Quantity must be at least 1.")
            continue
        price = item_price * qty
        tt_price += price
        break
    if user_input not in itemslist :
        print("Invalid input.")
        break
tax = tt_price * TAX_RATE
total_price = tt_price + tax
print(f"Subtotal: ${tt_price:.2f}")
print(f"Tax: ${tax:.2f}")   
print(f"Total: ${total_price:.2f}")


