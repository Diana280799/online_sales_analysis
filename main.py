from product import Product
from product_manager import ProductManager

manager = ProductManager ()

manager.add_product(Product("Laptop", 850, 5))
manager.add_product(Product("Phone", 500, 10))
manager.add_product(Product("Headphones", 75, 8))
manager.add_product(Product("Keyboard", 45, 12))
manager.add_product(Product("Mouse", 25, 20))

print("Available products:")
manager.display_products()

total = manager.total_inventory_value()
print(f"Total inventory value: {total:.2f} EUR")
