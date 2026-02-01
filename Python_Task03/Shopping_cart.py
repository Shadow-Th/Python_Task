cart = []
total_price = 0.0
total_item = 0
itemslist = {"Dress": 49.99, "Shirt": 29.99, "Jeans": 39.99, "Shoes": 59.99, "Hat": 19.99, "Socks": 9.99, "Handbag": 89.99}
while True:
    val =  int(input("Enter 1 to add items \n"
                "Enter 2 to view items in cart \n" 
                "Enter 3 to delete items from cart \n" 
                "Enter 4 to checkout/pay \n"
                "Enter 5 to exit \n"))
    if val == 1:
        items = input("Enter the items to add to cart: ").split(",")
        for item in items:
                if item in itemslist:
                    cart.append(item)
                    total_price += itemslist[item]
                    total_item+=1 
                    print(f"{item} added to cart.")
                    print("Total price:", total_price)
                    print(cart)
    elif val ==2:
        if not cart:
            print("Cart is empty.")
        else:
            for item in cart:
                print({"Item": item})
                print("Total Price:", total_price)
    elif val ==3:
        item_d= input("Enter the item to deltet from the cart:")
        if item_d in cart:
            cart.remove(item_d)
            total_price-=itemslist[item_d]
            total_item-=1
            print(cart)
    elif val ==4:
        print("Total items:", total_item)
        print("Total price:", total_price)
        payment = float(input("Enter the payment amount:"))
        if payment >= total_price:
            print("Payment successful!")
        else:
            print("Insufficient payment. ")
