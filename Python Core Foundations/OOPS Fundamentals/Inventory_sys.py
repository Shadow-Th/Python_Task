import json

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
    
     @price.setter
     def price(self, value):
        if value > 0:
            self.__price = value
         
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if product.product_id in self.products:
            self.products[product.product_id].stock += product.stock
            print(f" Quantity {self.products[product.product_id].stock}")
        else:
            self.products[product.product_id] = product
            print(f"Added new product: {product.name}")
        
    
    def sell_product(self, product_id, quantity):
        if product_id in self.products:
            item = self.products[product_id]
            if item.stock >= quantity:
                item.stock -= quantity 
                print(f"Sold {quantity} of {item.name}. Remaining: {item.stock}")
            else:
                print(f"Not enough stock for {item.name}!")
        else:
            print("Product ID not found.")

    def order_item(self, product_id, quantity):
        if product_id in self.products:
            self.products[product_id].stock += quantity
            print(f"Restocked {quantity} units of {self.products[product_id].name}.")
        else:
            print("Product not found in system.")
    
    def view_categories(self, product_id):
        categories = {p.category for p in self.products.values()}
        print(f"Categories in inventory: {', '.join(categories)}")

    def save_to_json(self, filename="inventory.json"):
        data = {}
        for pid, p in self.products.items():
            data[pid] = {
                "name": p.name,
                "category": p.category,
                "price": p.price,
                "stock": p.stock,
                "total price" : p.price * p.stock
            }
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

my_inventory = Inventory()
p1 = Product("P001", "Laptop", 1200, 10, "Electronics")
p2 = Product("P002", "Coffee", 5, 50, "Groceries")
my_inventory.add_product(p1)
my_inventory.add_product(p2)
my_inventory.sell_product("P001", 3)  
my_inventory.order_item("P002", 20)  
my_inventory.sell_product("P001", 15) 
my_inventory.save_to_json("inventory.json")

        


             
             
         