# Product Catalogue
products = {
    "P101": {"name": "Headphones", "category": "Electronics", "price": 799, "stock": 10},
    "P102": {"name": "Mouse", "category": "Electronics", "price": 299, "stock": 15},
    "P103": {"name": "Keyboard", "category": "Electronics", "price": 499, "stock": 8},
    "P104": {"name": "Notebook", "category": "Stationery", "price": 80, "stock": 20},
    "P105": {"name": "Pen", "category": "Stationery", "price": 20, "stock": 30},
    "P106": {"name": "Water Bottle", "category": "Lifestyle", "price": 250, "stock": 12}
}


# Display Products
def show_products():
    print("\n===== PRODUCT CATALOGUE =====")

    for product_id, product in products.items():
        print("\nProduct ID:", product_id)
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Price: Rs.", product["price"])
        print("Stock:", product["stock"])