class bankaccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print(f"{self.name} balance is {self.balance}")
    def withdrawal(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"{self.name} remaining balance is {self.balance}")
        else:
            print(f"insufficient balance")
name = bankaccount("mareesh", 1000)
deposit = int(input("enter a deposit amount:"))
withdrawal = int(input("enter a withdrawal amount:"))
print(name.deposit())
print(name.withdrawal())
print(name.balance())

