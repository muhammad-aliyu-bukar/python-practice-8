class Counter:
    def __init__(self, count=0):
        self.count = count

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def display(self):
        print(f"Current count: {self.count}")

c = Counter()
print("Counter starts at", c.count)
print("Incrementing...")
c.increment()
print("Incrementing...")
c.increment()
print("Decrementing...")
c.decrement()
print("Final count:", c.count)
