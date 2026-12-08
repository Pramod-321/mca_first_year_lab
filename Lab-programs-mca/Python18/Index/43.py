#Write a Python program to create a class representing a bank. 
# Include methods for managing customer accounts and transactions. 

class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, name, balance):
        self.accounts[name] = balance
        print("Account created successfully")

    def deposit(self, name, amount):
        if name in self.accounts:
            self.accounts[name] += amount
            print("Amount deposited:", amount)

    def withdraw(self, name, amount):
        if name in self.accounts:
            if self.accounts[name] >= amount:
                self.accounts[name] -= amount
                print("Amount withdrawn:", amount)
            else:
                print("Insufficient balance")

    def display(self, name):
        if name in self.accounts:
            print("Account Holder:", name)
            print("Balance:", self.accounts[name])


b = Bank()

b.create_account("Nikita", 5000)
b.deposit("Nikita", 1000)
b.withdraw("Nikita", 2000)
b.display("Nikita")