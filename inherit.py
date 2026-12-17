class Employee:
 def __init__(self, name, base_salary):
    self.name = name
    self.base_salary = base_salary 
class calculate(Employee): 
 def __init__(self, name, base_salary, bonus):
      super().__init__(name, base_salary)
      self.bonus = bonus

 def salary(self):
   return self.base_salary + self.bonus

 
name = input("enter your name:")
base_salary = float(input("enter your base salary:"))
bonus = float(input("enter your bonus amount:"))
obj = calculate(name, base_salary, bonus)
print(f"total payment is {obj.name}: {obj.salary()}")