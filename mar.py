a = int(input("enter a subject:"))
b = int(input("nter b subject:"))
c = int(input("enter c subject:"))
d = int(input("enter d subject:"))
total = a + b + c + d
print("total:" + str(total))

if total >= 350:
    print("grade pass")
elif total >= 200:
    print("grade a")
else:
    print("fail")
