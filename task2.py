total = 15
num = -1
while num <= total:
 num = int(input("enter a number:"))
 if num == 0:
    print("exited")
    break
 elif num < 0:
    print("negative number")
 elif num <= total:
        for i in range(1, num+1):
           print(num)
        print("it is satisfied")
 else:
    print("END")


                          