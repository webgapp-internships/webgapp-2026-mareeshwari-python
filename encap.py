class bankaccount:
  def __init__(self, owner, initial_balance):
    self.owner = owner
    self.__balance = initial_balance
  def balance(self,amount):
    if amount > 0:
       self.__balance += amount
       print(f"deposited {amount} successfully added!")
    else:
       print(f"invalid deposit amount!")
  def amount(self):
    return "self.__balance"
account = bankaccount("mareesh", 1000)
print("owner", account.owner)
account.balance(500)
print(account.amount)


    