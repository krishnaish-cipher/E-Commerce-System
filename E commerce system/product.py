class Product:
    def __init__(self, product_id, name, price):
        self._id = product_id
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}-₹{self.price}"


class ElectronicProduct(Product):
    def __init__(self, product_id, name, price, warranty_months):
        super().__init__(product_id, name, price)
        self.warranty_months = warranty_months

    def __str__(self):
        return f"{self.name}-₹{self.price} ({self.warranty_months} months warranty)"


class ClothingProduct(Product):
    def __init__(self, product_id, name, price, size):
        super().__init__(product_id, name, price)
        self.size = size