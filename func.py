def greet(name, greeting="hello"):
    return f"{greeting}, {name}"
print(greet("mareesh"))
print(greet("mareesh", "hi"))


def calculatebill(amount, tax_rate):
    tax = amount * tax_rate / 100
    total_amount = amount + tax
    return total_amount
a1 = calculatebill(100,5)
a2 = calculatebill(200,10)
print(f"total_amount: a1, {a1}")
print(f"total_amount: a2, {a2}")