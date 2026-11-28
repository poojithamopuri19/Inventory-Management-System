
from classes import Inventory
import math

inventory = Inventory()

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Low-Stock Alert")
    print("7. Total Inventory Value")
    print("8. Inventory Summary")
    print("9. Exit")

    choice = input("Enter your choice: ")

    try:

        # 1. Add Product
        if choice == "1":
            pid = int(input("Enter Product ID: "))
            name = input("Enter Product Name: ").strip()
            qty = int(input("Enter Quantity: "))
            price = float(input("Enter Price: "))

            if pid <= 0:
                print("Product ID must be positive!")

            elif not name or "," in name:
                print("Enter a valid product name without commas!")

            elif qty < 0:
                print("Quantity cannot be negative!")

            elif price < 0 or not math.isfinite(price):
                print("Enter a valid positive or zero price!")

            else:
                inventory.add_product(pid, name, qty, price)

        # 2. View All Products
        elif choice == "2":
            print("\nAvailable Products:")
            inventory.view_products()

        # 3. Search Product
        elif choice == "3":
            pid = int(input("Enter Product ID: "))
            inventory.search_product(pid)

        # 4. Update Product
        elif choice == "4":
            pid = int(input("Enter Product ID: "))
            name = input("Enter New Product Name: ").strip()
            qty = int(input("Enter New Quantity: "))
            price = float(input("Enter New Price: "))

            if pid <= 0:
                print("Product ID must be positive!")

            elif not name or "," in name:
                print("Enter a valid product name without commas!")

            elif qty < 0:
                print("Quantity cannot be negative!")

            elif price < 0 or not math.isfinite(price):
                print("Enter a valid positive or zero price!")

            else:
                inventory.update_product(pid, name, qty, price)

        # 5. Delete Product
        elif choice == "5":
            pid = int(input("Enter Product ID: "))

            confirm = input("Confirm deletion (yes/no): ").lower()

            if confirm == "yes":
                inventory.delete_product(pid)
            else:
                print("Deletion cancelled!")

        # 6. Low-Stock Alert
        elif choice == "6":
            print("\n===== LOW-STOCK PRODUCTS =====")
            inventory.low_stock()

        # 7. Total Inventory Value
        elif choice == "7":
            inventory.total_inventory_value()

        # 8. Inventory Summary
        elif choice == "8":
            print("\n===== INVENTORY SUMMARY =====")
            inventory.inventory_summary()

        # 9. Exit
        elif choice == "9":
            print("Thank you for using Inventory Management System!")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Invalid input! Please enter valid numerical values.")
