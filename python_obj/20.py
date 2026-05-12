class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def check_balance(self):
        return self.balance

account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)

print(account.check_balance())