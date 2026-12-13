
class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    def display_details(self):
        print("\n--- Account Details ---")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append("Deposited: " + str(amount))
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transactions.append("Withdrawn: " + str(amount))
            print("Amount Withdrawn Successfully!")
        else:
            print("Insufficient Balance or Invalid Amount!")

    def show_history(self):
        print("\n--- Transaction History ---")
        if not self.transactions:
            print("No Transactions Yet")
        else:
            for transaction in self.transactions:
                print(transaction)


print("===== Welcome to Banking System =====")

name = input("Enter Account Holder Name: ")
account_number = input("Enter Account Number: ")

account = BankAccount(name, account_number)

print("\nAccount Created Successfully!")

amount = float(input("\nEnter Deposit Amount: "))
account.deposit(amount)

amount = float(input("\nEnter Withdraw Amount: "))
account.withdraw(amount)

account.show_history()
account.display_details()
