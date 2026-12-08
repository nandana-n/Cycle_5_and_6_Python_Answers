class BankAccount:
    def __init__(self, name, acc_no, acc_type, balance):
        self.name = name
        self.acc_no = acc_no
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Please collect your cash")
        else:
            print("Insufficient balance")

    def display(self):
        print("\nName:", self.name)
        print("Account number:", self.acc_no)
        print("Account type:", self.acc_type)
        print("Balance:", self.balance)


name = input("Enter name: ")
acc_no = input("Enter account number: ")
acc_type = input("Enter account type: ")
balance = float(input("Enter initial balance: "))

account = BankAccount(name, acc_no, acc_type, balance)
account.deposit(float(input("Enter deposit amount: ")))
account.withdraw(float(input("Enter withdrawal amount: ")))
account.display()
