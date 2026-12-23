import random
from cart import Cart

from product import Product
from product_manager import ProductManager

manager = ProductManager ()

manager.add_product(Product("Gaming Laptop", 850, 7))
manager.add_product(Product("Smartphone", 500, 15))
manager.add_product(Product("Headphones", 75, 10))
manager.add_product(Product("Keyboard", 45, 12))
manager.add_product(Product("Mouse", 25, 20))

cart = Cart()

selected_products = random.sample(manager.products, 3)

for product in selected_products:
    cart.add_product(product)
    
print("Shopping cart:")
cart.display_cart()

cart_total = cart.total_cart_value()
print(f"Total cart value: {cart_total:.2f} EUR")
