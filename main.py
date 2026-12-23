import random
from cart import Cart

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

cart = Cart()

selected_products = random.sample(manager.products, 3)

for product in selected_products:
    cart.add_product(product)
    
print("Shopping cart:")
cart.display_cart()

cart_total = cart.total_cart_value()
print(f"Total cart value: {cart_total:.2f} EUR")
