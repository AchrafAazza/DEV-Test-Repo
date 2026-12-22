"""
Store Management System
Created by: Student 2 (Your Classmate)

Manages store inventory and sales
"""


class Store:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget
        self.inventory = {}
        self.sales = []

    def add_product(self, product_name, quantity, price):
        """Add product to store inventory"""
        if product_name in self.inventory:
            self.inventory[product_name]['quantity'] += quantity
        else:
            self.inventory[product_name] = {
                'quantity': quantity,
                'price': price
            }
        print(f"✅ Added {quantity} {product_name}(s) to inventory")

    def sell_product(self, product_name, quantity):
        """Sell product from inventory"""
        if product_name not in self.inventory:
            print(f"❌ Product {product_name} not found")
            return False

        if self.inventory[product_name]['quantity'] < quantity:
            print(f"❌ Not enough {product_name} in stock")
            return False

        price = self.inventory[product_name]['price']
        total_sale = quantity * price

        self.inventory[product_name]['quantity'] -= quantity
        self.sales.append({
            'product': product_name,
            'quantity': quantity,
            'amount': total_sale
        })
        self.budget += total_sale

        print(f"✅ Sold {quantity} {product_name}(s) for ${total_sale:.2f}")
        return True

    def get_inventory(self):
        """Display current inventory"""
        print("\n📦 Inventory:")
        for product, details in self.inventory.items():
            print(f"  {product}: {details['quantity']} units @ ${details['price']:.2f}")

    def get_sales_total(self):
        """Calculate total sales"""
        return sum(sale['amount'] for sale in self.sales)

    def show_summary(self):
        """Display store summary"""
        print(f"\n🏪 Store: {self.name}")
        print(f"💰 Budget: ${self.budget:.2f}")
        print(f"📊 Total Sales: ${self.get_sales_total():.2f}")
        self.get_inventory()


if __name__ == "__main__":
    # Example usage
    store = Store("Tech Store", 1000)
    store.add_product("Laptop", 5, 800)
    store.add_product("Mouse", 20, 25)
    store.sell_product("Laptop", 2)
    store.sell_product("Mouse", 5)
    store.show_summary()
