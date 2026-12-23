class Cart:
    def __init__(self):
        self.cart_items = []
        
    def add_product(self, product):
        self.cart_items.append(product)
        
    def total_cart_value(self):
        total = 0
        for product in self.cart_items:
            total += product.price
        return total
        
    def display_cart(self):
        for product in self.cart_items:
            print(f"Product: {product.name}")
            print(f"Price: {product.price:.2f} EUR")
            print()
       