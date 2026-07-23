from exceptions import ProductNotFoundError, OutOfStockError

class Inventory:
    def __init__(self):
        self.products = {}

    def add_new_product(self, product, stock):
        self.products[product._id] = {
            "Product" : product,
            "Stock" : stock
        }

    def display_inventory(self):
        print("======INVENTORY======")

        for product_id, details in self.products.items():
            product = details['Product']
            stock = details['Stock']

        print(f"Id:{product_id}")
        print(product)
        print(f"Stocks:{stock}")
        print("-" * 30)

    def restock_product(self, product_id, quantity):
        print(self.products)
        self.products[product_id]["Stock"] += quantity

    def reduce_stock(self, product_id, quantity):
        if product_id not in self.products:
            raise ProductNotFoundError(f"Product with id {product_id} not found")
        if self.products[product_id]["Stock"] < quantity:
            raise OutOfStockError(f"Not enough stock for product {product_id}")
        self.products[product_id]["Stock"] -= quantity