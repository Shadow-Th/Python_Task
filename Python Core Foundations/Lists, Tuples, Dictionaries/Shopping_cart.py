class Store:
    def __init__(self):
        self.inventory = {
            "Dress": 49.99, "Shirt": 29.99, "Jeans": 39.99
        }

    def show_items(self):
        if not self.inventory:
            print("The store is empty.")
        for item, price in self.inventory.items():
            print(f"Product: {item:12} | Price: ${price:.2f}")

class Seller:
    def __init__(self, store):
        self.store = store

    def menu(self):
        while True:
            print("1. Add/Update Product\n2. Remove Product\n3. View Store\n4. to Main Menu")
            choice = input("Select: ")
            
            if choice == "1":
                name = input("Item name: ").strip().capitalize()
                price = float(input(f"Enter price for {name}: "))
                self.store.inventory[name] = price
                print(f"Success: {name} is now in the store.")
            elif choice == "2":
                name = input("Item to remove: ").strip().capitalize()
                if self.store.inventory.pop(name, None):
                    print(f"Removed {name} from inventory.")
                else:
                    print("Error: Item not found.")
            elif choice == "3":
                self.store.show_items()
            elif choice == "4":
                break

class Buyer:
    def __init__(self, store):
        self.store = store
        self.cart = []
        self.total = 0.0

    def menu(self):
        while True:
            print("1. Search Item\n2. Add to Cart\n3. View Cart & Total\n4. Checkout\n5. Main Menu")
            choice = input("Select: ")

            if choice == "1":
                chh = input("Search for: ").strip().capitalize()
                if chh in self.store.inventory:
                    print(f"Result: {chh} is available for ${self.store.inventory[chh]}")
                else:
                    print("IItem not available.")
            
            elif choice == "2":
                name = input("Item name to buy: ").strip().capitalize()
                if name in self.store.inventory:
                    self.cart.append(name)
                    self.total += self.store.inventory[name]
                    print(f"Added {name} to your cart.")
                else:
                    print("Invalid item name.")

            elif choice == "3":
                print(f"Your Cart: {', '.join(self.cart) if self.cart else 'Empty'}")
                print(f"Total Amount: ${self.total:.2f}")

            elif choice == "4":
                if self.total == 0:
                    print("Your cart is empty!")
                    continue
                print(f"Final Total: ${self.total:.2f}")
                payment = float(input("Enter payment amount: "))
                if payment >= self.total:
                    print(f"Payment Successful! Change: ${payment - self.total:.2f}")
                    self.cart, self.total = [], 0.0
                else:
                    print("Payment Failed")
            
            elif choice == "5":
                break

market_store = Store()
seller_user = Seller(market_store)
buyer_user = Buyer(market_store)

while True:
    print("="*30)
    print("1. Seller")
    print("2. Buyer")
    print("3. Exit")
    
    mode = input("Select: ")

    if mode == "1":
        seller_user.menu()
    elif mode == "2":
        buyer_user.menu()
    elif mode == "3":
        break
    else:
        print("Invalid option. Please try again.")