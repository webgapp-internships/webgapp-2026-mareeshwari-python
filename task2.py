total = 15
i = 1
found = False
num = int(input("enter a number:"))
while  num >= 1 and num <= total:
    if num == i:
        print("number is found")
        found = True
        break
    i += 1
if num == 0:
    print("condition is stopped")
elif num < 0:
    print("negative number")
elif num > total:
           print("num is  greater then total")
           print("exited")
else:
    print("END")


                          