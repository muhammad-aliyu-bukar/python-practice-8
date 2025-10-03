class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = float(price)

    def __str__(self):
        return f"{self.name} ${self.price}"

class Customer:
    def __init__(self, name: str):
        self.name = name
        self.cart = []

    def add_to_cart(self, product: Product):
        self.cart.append(product)
        print(f"{self.name} adds {product.name}")

    def checkout(self):
        total = sum(p.price for p in self.cart)
        print(f"{self.name}'s checkout total: ${total}")
        return total

class Store:
    def __init__(self):
        self.products = []

    def add_product(self, product: Product):
        self.products.append(product)

    def list_products(self):
        print("Store products:")
        for p in self.products:
            print(p)

    def find_product(self, name: str):
        for p in self.products:
            if p.name.lower() == name.lower():
                return p
        return None


s = Store()
s.add_product(Product("Laptop", 700))
s.add_product(Product("Mouse", 20))
s.add_product(Product("Keyboard", 50))
s.add_product(Product("Book", 10))
s.add_product(Product("Pen", 2))
s.list_products()
alice = Customer("Alice")
bob = Customer("Bob")
alice.add_to_cart(s.find_product("Laptop"))
alice.add_to_cart(s.find_product("Pen"))
bob.add_to_cart(s.find_product("Mouse"))
bob.add_to_cart(s.find_product("Book"))
alice.checkout()
bob.checkout()
print("Top spender: Alice (example)")
