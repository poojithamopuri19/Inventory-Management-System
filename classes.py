
class Product:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price


class Inventory:
    def __init__(self):
        self.products = {}
        self.load_data()

    # 1. Save data permanently
    def save_data(self):
        with open("data.txt", "w", encoding="utf-8") as file:
            for p in self.products.values():
                file.write(f"{p.product_id},{p.name},{p.quantity},{p.price}\n")

    # 2. Load existing data
    def load_data(self):
        try:
            with open("data.txt", "r", encoding="utf-8") as file:
                for line in file:
                    if line.strip():
                        pid, name, qty, price = line.strip().split(",")

                        self.products[int(pid)] = Product(
                            int(pid), name, int(qty), float(price)
                        )

        except FileNotFoundError:
            pass

    # 3. Add product (Create)
    def add_product(self, product_id, name, quantity, price):
        if product_id in self.products:
            print("Product ID already exists!")

        else:
            self.products[product_id] = Product(
                product_id, name, quantity, price
            )

            self.save_data()
            print("Product added successfully!")

    # 4. View all products (Read)
    def view_products(self):
        if not self.products:
            print("Inventory is empty!")

        else:
            for p in self.products.values():
                print("Product ID:", p.product_id)
                print("Product Name:", p.name)
                print("Quantity:", p.quantity)
                print("Price: Rs.", p.price)
                print("-------------------------")

    # 5. Search product (Read)
    def search_product(self, product_id):
        if product_id in self.products:
            p = self.products[product_id]

            print("Product ID:", p.product_id)
            print("Product Name:", p.name)
            print("Quantity:", p.quantity)
            print("Price: Rs.", p.price)

        else:
            print("Product not found!")

    # 6. Update product (Update)
    def update_product(self, product_id, name, quantity, price):
        if product_id in self.products:
            p = self.products[product_id]

            p.name = name
            p.quantity = quantity
            p.price = price

            self.save_data()
            print("Product updated successfully!")

        else:
            print("Product not found!")

    # 7. Delete product (Delete)
    def delete_product(self, product_id):
        if product_id in self.products:
            del self.products[product_id]

            self.save_data()
            print("Product deleted successfully!")

        else:
            print("Product not found!")

    # 8. Low-stock alert
    def low_stock(self):
        found = False

        for p in self.products.values():
            if p.quantity <= 5:
                print("Product ID:", p.product_id)
                print("Product Name:", p.name)
                print("Available Stock:", p.quantity)

                if p.quantity == 0:
                    print("Alert: Out of stock!")
                else:
                    print("Alert: Restocking required!")

                print("-------------------------")
                found = True

        if not found:
            print("No low-stock products!")

    # 9. Total inventory value
    def total_inventory_value(self):
        total = 0

        for p in self.products.values():
            total += p.quantity * p.price

        print(f"Total Inventory Value: Rs. {total:,.2f}")

    # 10. Inventory summary
    def inventory_summary(self):
        total_products = len(self.products)
        total_stock = 0
        low_stock_count = 0
        out_of_stock_count = 0

        for p in self.products.values():
            total_stock += p.quantity

            if p.quantity <= 5:
                low_stock_count += 1

            if p.quantity == 0:
                out_of_stock_count += 1

        print("Total Unique Products:", total_products)
        print("Total Available Stock:", total_stock)
        print("Low-Stock Products:", low_stock_count)
        print("Out-of-Stock Products:", out_of_stock_count)
