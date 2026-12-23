from products import show_products
from budget import budget_recommendations
from shopping import add_to_cart, view_cart, place_order, view_order_status

# Storing user details
users = {}
current_user =""
#  Registration
def register():
    print("\n===== USER REGISTRATION =====")

    user_id = input("Create a user ID: ")
    password = input("Enter a password: ")

    if user_id == "" or password == "":
        print("User ID and Password cannot be empty.")
    elif user_id in users:
        print("User ID already exists.")
    else:
        users[user_id] = password
        print("Registration successful!")


# Login
def login():
    print("\n===== USER LOGIN =====")

    user_id = input("Enter User ID: ")
    password = input("Enter Password: ")

    if user_id in users and users[user_id] == password:
        global current_user
        current_user = user_id
        print("Login successful!")
        return user_id
    else:
        print("Invalid User ID or Password.")
        return None


# User Menu
def user_menu(user):
    cart = {}
    orders=[]
    while True:
        print("\n===== USER MENU =====")
        print("Welcome,", user)
        print("1. View Products")
        print("2. Budget-Based Recommendations")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Place order")
        print("6. Order Status")
        print("7. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            budget_recommendations()
        elif choice == "3":
            add_to_cart(cart)
        elif choice == "4":
            view_cart(cart)

        elif choice == "5":
            place_order(cart,orders)

        elif choice == "6":
            view_order_status(orders) 

        elif choice == "7":
            print("Logout successful!")
            break
        else:
            print("Invalid choice. Please try again.")


# Main Menu
while True:
    print("\n===== NEEDWISE =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        user = login()
        if user:
            user_menu(user)
    elif choice == "3":
        print("Thank you for using NeedWise!")
        break
    else:
        print("Invalid choice. Please try again.")