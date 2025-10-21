class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount} into account {self.account_number}")

    def withdraw(self, amount):
        if self.balance < amount:
            print(f"Insufficient balance; available balance: {self.balance}")
            return
        else:
            self.balance -= amount
            print(f"Withdrawn {amount} from account {self.account_number}")
    def check_balance(self):
        return self.balance

account1 = BankAccount("1234567890", 1000)
account1.deposit(500)
account1.withdraw(2000)
print(f"Available balance: {account1.check_balance()}")

print("===========================================")

account2 = BankAccount("0987654321", 2000)
account2.deposit(1000)
account2.withdraw(500)
print(f"Available balance: {account2.check_balance()}")