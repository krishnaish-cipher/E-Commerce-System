from product import Product, ElectronicProduct, ClothingProduct
from inventory import Inventory
from cart import ShoppingCart

inventory = Inventory()
cart = ShoppingCart()

laptop = ElectronicProduct('P101', "Laptop", 65000, 16)
shirt = ClothingProduct('P102', "T-Shirt", 600, "M")

inventory.add_new_product(laptop, 10)
inventory.add_new_product(shirt, 12)

print("\nCurrent Inventory\n")
inventory.display_inventory()

print("\nAdding products to cart..\n")
cart.add_to_cart(inventory, 'P101', 2)
cart.add_to_cart(inventory, 'P102', 3)

print("\nCart:\n")
cart.display_cart()

print("\nInventory After Purchase\n")
inventory.display_inventory()
