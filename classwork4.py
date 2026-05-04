class Product:
    def __init__(self):
        self.stock_count = 50

    def buy(self, quantity):
        if quantity <= self.stock_count:
            self.stock_count -= quantity
            print("Order Successful")
            print("Remaining Stock:", self.stock_count)
        else:
            print("Error: Out of stock")


# Creating object
product = Product()

# Buying products
product.buy(20)

# Trying to buy more than available stock
product.buy(40)