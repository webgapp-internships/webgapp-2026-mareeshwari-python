pin = 1234
attempts =0
max_attempts = 3
while attempts < max_attempts:
    user_input = int(input("enter your pin: "))
    if user_input == pin:
        print("access granted")
    else:
        attempts += 1
        print(f"access denied. {max_attempts - attempts} attempts remaining")
else:
    print("maximum attempts reached. access denied")

    

