class ShoppingCart:
    def __init__(self):
        self.total = 0

    def add(self, quantity, price):
        self.total += quantity * price

    def get_total(self):
        return self.total

cart = ShoppingCart()
cart.add(2, 200)
cart.add(5, 20)

print(cart.get_total())