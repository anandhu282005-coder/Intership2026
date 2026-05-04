class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item_name, price):
        item = {
            "name": item_name,
            "price": price
        }
        self.items.append(item)

    def show_cart(self):
        print(self.items)


# Creating object
cart = Cart()

# Adding items
cart.add_item("Laptop", 50000)
cart.add_item("Mouse", 800)

# Display cart
cart.show_cart()