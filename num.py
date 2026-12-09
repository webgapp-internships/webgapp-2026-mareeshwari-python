even_number = 0
odd_number = 0
for num in range(1,15):
    if num % 2== 0:
        even_number += 1
    else:
        odd_number += 1

print(f"total even numbers: {even_number}")
print(f"total odd numbers: {odd_number}")
