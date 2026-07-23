from exceptions import ProductNotFoundError, OutOfStockError

class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, inventory, product_id, quantity):
        try:
            inventory.reduce_stock(product_id, quantity)

            product = inventory.products[product_id]["Product"]
            if product_id in self.items:
               self.items[product_id]["quantity"] += quantity
            else:
               self.items[product_id] = {
                "product": product_id,
                "quantity": quantity
            }

        except ProductNotFoundError:
            print("Product not found")

        except OutOfStockError:
            print("Product out of stock")

    def display_cart(self):
        print("====== SHOPPING CART ======")

        if not self.items:
            print("You cart is empty")
            return

        total_items = 0

        for product_id, details in self.items.items():
            product = details["product"]
            quantity = details["quantity"]

            print(f"Id:{product_id}")
            print(product)
            print(f"Quantity:{quantity}")
            print("-" * 30)

            total_items += quantity

        print(f"Total items: {total_items}")