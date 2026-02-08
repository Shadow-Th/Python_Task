import json, os
from datetime import datetime

class Product:
    def __init__(self, product_id, name, price, stock, category):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.__price = price
        self.__stock = stock

    @property
    def stock(self):
        return self.__stock
    
    @stock.setter
    def stock(self, value):
        if value >= 0:
            self.__stock = value
        else:
            print("Error: Stock cannot be negative!")

    @property
    def price(self):
        return self.__price
    
    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.__price,
            "stock": self.__stock,
            "category": self.category
        }

class Inventory:
    def __init__(self, filename = "inventory.json"):
        self.filename = filename
        self.products = {}
        self.logs = []
        self.load_from_json() 

    def save_to_json(self):
        data = {
            "products": {pid: p.to_dict() for pid, p in self.products.items()},
            "logs": self.logs
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)
    

    def load_from_json(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for pid, p_info in data.get("products", {}).items():
                    self.products[pid] = Product(
                        p_info['product_id'], p_info['name'], 
                        p_info['price'], p_info['stock'], p_info['category']
                    )
                self.logs = data.get("logs", [])
                print(f"Loaded {len(self.products)} products from storage.")

    def _add_log(self, user, action, pid, qty):
        self.logs.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user": user,
            "action": action,
            "product_id": pid,
            "quantity": qty
        })

    def add_product(self, product, user_role):
        if user_role not in ["manager", "staff"]:
            print("Access Denied: Only staff can add products.")
            return

        if product.product_id in self.products:
            self.products[product.product_id].stock += product.stock
        else:
            self.products[product.product_id] = product
        
        self._add_log(user_role, "ADD/RESTOCK", product.product_id, product.stock)
        print(f"Inventory Updated: {product.name}")

    def sell_product(self, product_id, quantity, user_name):
        if product_id in self.products:
            item = self.products[product_id]
            if item.stock >= quantity:
                item.stock -= quantity 
                self._add_log(user_name, "SALE", product_id, quantity)
                print(f"Sold {quantity} of {item.name} to {user_name}.")
            else:
                print(f"Insufficient stock!")
        else:
            print("Product ID not found.")

    def view_logs(self, user_role):
        if user_role == "manager":
            for entry in self.logs:
                print(f"[{entry['timestamp']}] {entry['user']} performed {entry['action']} on {entry['product_id']} (Qty: {entry['quantity']})")
        else:
            print("Access Denied: Managers only.")


my_inv = Inventory()
users = {"admin": "manager", "worker": "staff"}

username = input("Enter Username: ")
role = users.get(username)
print(f"Logged in as: {role.capitalize()}")

while True:
    print("\n1. View Products | 2. Buy Product | 3. Add/Restock (Staff) | 4. View Audit Logs (Manager) | 5. Exit")
    choice = input("Select: ")

    if choice == "1":
        for pid, p in my_inv.products.items():
            print(f"ID: {pid} | Name: {p.name} | Price: ${p.price} | Stock: {p.stock}")

    elif choice == "2":
        pid = input("Product ID: ")
        qty = int(input("Quantity: "))
        my_inv.sell_product(pid, qty, username)

    elif choice == "3":
        if role in ["manager", "staff"]:
            pid = input("ID: ")
            name = input("Name: ")
            price = float(input("Price: "))
            stock = int(input("Quantity: "))
            cat = input("Category: ")
            my_inv.add_product(Product(pid, name, price, stock, cat), role)
        else:
            print("Denied.")

    elif choice == "4":
        my_inv.view_logs(role)

    elif choice == "5":
        break
        


             
             
         