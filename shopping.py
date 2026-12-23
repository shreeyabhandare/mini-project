from products import products, show_products
from delivery import delivery_details

order_count = 1000
# Add product to cart
def add_to_cart(cart):
    show_products()

    while True:
        product_id = input("\nEnter Product ID: ")

        if product_id in products:
            quantity = int(input("Enter quantity: "))

            old_quantity = cart.get(product_id, 0)

            if quantity > 0 and old_quantity + quantity <= products[product_id]["stock"]:
                cart[product_id] = old_quantity + quantity
                print("Product added to cart!")
            else:
                print("Invalid quantity.")

        else:
            print("Product not found.")

        choice = input("\nDo you want to add another product? (yes/no): ")

        if choice != "yes":
            break

# View Cart
def view_cart(cart):
    if cart == {}:
        print("Cart is empty.")

    else:
        total = 0

        print("\n===== MY CART =====")

        for product_id in cart:
            price = products[product_id]["price"]
            quantity = cart[product_id]
            amount = price * quantity

            print("\nProduct:", products[product_id]["name"])
            print("Price: Rs.", price)
            print("Quantity:", quantity)
            print("Amount: Rs.", amount)

            total = total + amount

        print("\nGrand Total: Rs.", total)

# Place Order
def place_order(cart, orders):

    if cart == {}:
        print("Cart is empty.")
        return

    view_cart(cart)

    confirm = input("\nPlace order? (yes/no): ")

    if confirm == "yes":

        details = delivery_details()

        if details == None:
            return

        print("\n===== PAYMENT SUMMARY =====")
        print("1. Cash on delivery")
        print("2. Credit Card")
        print("3. GPay")

        payment = input("Select payment method: ")

        if payment == "1":
            method = "Cash on delivery"

        elif payment == "2":
            method = "Credit Card"

        elif payment == "3":
            method = "GPay"

        else:
            print("Invalid choice.")
            return
        global order_count
        order_count = order_count + 1
        order_id = "NW" + str(order_count)
        
        orders.append({
            "order_id": order_id,
            "status": "Order Placed",
            "details": details,
            "payment": method
        })
        print("Your Order Id: ",order_id)
        print("\nOrder placed successfully!")
        print("Payment Method:", method)

        cart.clear()

    else:
        print("Order cancelled.")

# Order Status
def view_order_status(orders):
    print("\n===== ORDER STATUS =====")

    if orders == []:
        print("No orders placed yet.")

    else:
        for i in range(len(orders)):
            print("Order ID:", orders[i]["order_id"] )
            print("Status:", orders[i]["status"])
            print("Customer:", orders[i]["details"]["name"])
            print("Address:", orders[i]["details"]["address"])
            print("Payment:", orders[i]["payment"])