# Customer Delivery Details
def delivery_details():
    print("\n===== DELIVERY DETAILS =====")

    name = input("Enter your name: ")
    mobile = input("Enter mobile number: ")
    address = input("Enter delivery address: ")

    if name == "" or mobile == "" or address == "":
        print("Please fill all details.")
        return None

    if not mobile.isdigit() or len(mobile) != 10:
        print("Enter valid mobile number.")
        return None

    details = {
        "name": name,
        "mobile": mobile,
        "address": address
    }

    return details