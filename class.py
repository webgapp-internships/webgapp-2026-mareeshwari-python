class show:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        return f"{self.name} is displaying!"
mareesh = show("mareesh", 20)
Aathi = show("Aathi", 21)
print(mareesh.display())
print(Aathi.display())
