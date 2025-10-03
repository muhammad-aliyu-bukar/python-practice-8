class Account:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        print(f"Deposited ${amount} into {self.owner}'s account")

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        print(f"Withdrew ${amount} from {self.owner}'s account")

    def __str__(self):
        return f"{self.owner} with ${self.balance:.2f}"

class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account: Account):
        self.accounts.append(account)
        print(f"Account created: {account.owner} with ${account.balance}")

    def total_balance(self):
        return sum(a.balance for a in self.accounts)

    def richest_account(self):
        if not self.accounts:
            return None
        return max(self.accounts, key=lambda a: a.balance)

bank = Bank()
a1 = Account("Alice", 500)
a2 = Account("Bob", 700)
bank.add_account(a1); bank.add_account(a2)
a1.deposit(200)
a2.withdraw(100)
print("\nTotal balance in bank:", bank.total_balance())
rich = bank.richest_account()
if rich:
     print("Richest account:", rich.owner, "with $", f"{rich.balance:.2f}")
