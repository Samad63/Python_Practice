

class Bank_Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficent balance")
 
    def display(self):
        print("Account holder:", self.name)
        print("Balance:", self.balance)

a1 = Bank_Account("Samad", 5000)
a1.deposit(2000)
a1.withdraw(1000)
a1.display()

a2 = Bank_Account("Arman", 6000)
a2.deposit(3000)
a2.withdraw(2000)
a2.display()

    
