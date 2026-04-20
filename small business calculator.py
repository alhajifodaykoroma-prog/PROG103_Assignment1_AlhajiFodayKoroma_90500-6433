# Edusan & Sons Enterprise Sales Calculator
# This Calculator program helps record and calculate sales

products = []
DISCOUNT_RATE = 0.05
DISCOUNT_THRESHOLD = 1000


# Function to add product
def add_product():
    name = input("Enter product name: ").strip()

    if name == "":
        print("Product name cannot be empty.\n")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per item: "))

        if quantity <= 0 or price <= 0:
            print("Quantity and price must be greater than 0.\n")
            return

    except ValueError:
        print("Invalid input! Please enter numbers only.\n")
        return

    total = quantity * price

    product = {
        "name": name,
        "quantity": quantity,
        "price": price,
        "total": total
    }

    products.append(product)
    print("Product added successfully!\n")


# Function to view sales
def view_sales():
    if not products:
        print("\nNo products added yet.\n")
        return

    total_sales = 0

    print("\nSales Summary")
    print("----------------------------")

    for i, product in enumerate(products, start=1):
        print(f"Product #{i}")
        print(f"Name: {product['name']}")
        print(f"Quantity: {product['quantity']}")
        print(f"Price per item: Le{product['price']}")
        print(f"Total: Le{product['total']}")
        print("----------------------------")
        total_sales += product["total"]

    print(f"Total Sales : Le{total_sales}")

    # Discount
    if total_sales >= DISCOUNT_THRESHOLD:
        discount = total_sales * DISCOUNT_RATE
        final_amount = total_sales - discount

        print(f"Discount (5%): Le{discount}")
        print(f"Final Amount: Le{final_amount}")
    else:
        print("No discount applied")


# Simple delete feature (bonus marks)
def delete_product():
    if not products:
        print("\nNo products to delete.\n")
        return

    view_sales()

    try:
        choice = int(input("Enter product number to delete: "))

        if 1 <= choice <= len(products):
            removed = products.pop(choice - 1)
            print(f"{removed['name']} deleted successfully.\n")
        else:
            print("Invalid product number.\n")

    except ValueError:
        print("Please enter a valid number.\n")


# Main function
def main():
    while True:
        print("\nSmall Business Sales Calculator")
        print("1. Add Product")
        print("2. View Sales")
        print("3. Delete Product")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_sales()
        elif choice == "3":
            delete_product()
        elif choice == "4":
            print("Thank you for using system")
            break
        else:
            print("Invalid choice. Try again.\n")


# Run program
if __name__ == "__main__":
    main()