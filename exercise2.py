class Item:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = float(price)

    def __str__(self):
        return f"{self.name} (${self.price})"

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item: Item):
        self.items.append(item)
        print(f"Adding {item.name} (${item.price})")

    def total_price(self):
        total = 0.0
        for item in self.items:
            total += item.price
        return total

cart = ShoppingCart()
cart.add_item(Item("Apple", 2))
cart.add_item(Item("Milk", 1.5))
cart.add_item(Item("Bread", 2.5))
cart.add_item(Item("Eggs", 3))
cart.add_item(Item("Juice", 4))
print("\nTotal price in cart: $", cart.total_price())