class InsufficientStockError(Exception):
    pass


class Product:
    def __init__(self, stock):
        self.stock = stock

    def add(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        if quantity > self.stock:
            raise InsufficientStockError()
        self.stock -= quantity


def process_inventory(initial_stock, operations):
    product = Product(initial_stock)
    for command, quantity in operations:
        if quantity <= 0:
            print("Invalid Quantity")
        elif command == "ADD":
            product.add(quantity)
            print(f"Stock: {product.stock}")
        elif command == "SELL":
            try:
                product.sell(quantity)
                print(f"Sold: {quantity}, Stock: {product.stock}")
            except InsufficientStockError:
                print("Insufficient Stock")
    print(f"Final Stock: {product.stock}")
