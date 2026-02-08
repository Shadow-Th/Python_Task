class Product:
    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price
    
    @property
    def total_price(self):
        return self.quantity * self.price

    def __repr__(self):
        return f"{self.product} (Qty: {self.quantity}, Price: {self.price}, Total Price: {self.total_price})"
    
inventory = {} 

class Seller:
    def add_items(self, product, quantity, price):
        if product in inventory:
            print(f"Product already exists.")
            inventory[product].quantity += quantity
        else:
            inventory[product] = Product(product, quantity, price)
            print(f"Added {product} to inventory.")

    def view_items(self):
        for item in inventory.values():
            print(item)

    def delete_item(self, product):
        if product in inventory:
            del inventory[product]
            print(f"Deleted {product} from inventory.")

class Customer:
    def search_item(self, product):
        if product in inventory:
            return f"Found: {inventory[product]}"
        return "Product not available."

    def buy_items(self, product, quantity):
        if product in inventory:
            product_name = inventory[product]
            if product_name.quantity >= quantity:
                total_price = quantity * product_name.price
                product_name.quantity -= quantity
                print(f"Purchased {quantity} {product}(s) for ${total_price}.")
            else:
                print(f"Not enough stock")
        else:
            print("Product not found.")

store_owner = Seller()
customer = Customer()
while True:
        print("1. Seller")
        print("2. Customer")
        print("3. Exit")
        n = input("")
        if n == "1":
            print("\nSeller 1. Add/Restock  2. Delete Product  3. View Inventory")
            choice = input("")
            if choice == "1":
                p = input("Product Name: ")
                q = int(input("Quantity: "))
                pr = float(input("Price: "))
                store_owner.add_items(p, q, pr)
            elif choice == "2":
                p = input("Product Name: ")
                store_owner.delete_item(p)
            elif choice == "3":
                store_owner.view_items()
        elif n == "2":
            print("\nCustomer 1. Search Item  2. Buy Item  3. View All")
            choice = input("")
            if choice == "1":
                p = input("Search for: ")
                print(customer.search_item(p))
            elif choice == "2":
                p = input("Product to buy: ")
                q = int(input("Quantity: "))
                customer.buy_items(p, q)
            elif choice == "3":
                store_owner.view_items()
        elif n == "3":
            break
        else:
            print("Invalid input.")