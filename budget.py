from products import products

# Budget-Based Recommendations
def budget_recommendations():
    print("\n===== BUDGET RECOMMENDATIONS =====")

    print("1. Electronics")
    print("2. Stationery")
    print("3. Lifestyle")

    choice = input("Select a category: ")

    if choice == "1":
        category = "Electronics"
    elif choice == "2":
        category = "Stationery"
    elif choice == "3":
        category = "Lifestyle"
    else:
        print("Invalid category.")
        return

    budget = int(input("Enter your budget in Rs.: "))

    if budget <= 0:
        print("Budget must be greater than zero.")
        return

    found = False

    print("\n===== RECOMMENDED PRODUCTS =====")

    for product_id, product in products.items():
        if product["category"] == category and product["price"] <= budget and product["stock"] > 0:
            print("\nProduct ID:", product_id)
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Price: Rs.", product["price"])
            print("Stock:", product["stock"])
            found = True

    if found == False:
        print("No products available within your budget.")