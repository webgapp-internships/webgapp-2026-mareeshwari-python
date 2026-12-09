Name = input("what is your Name?")
maths = int(input("enter your maths mark:"))
science = int(input("enter your science mark:"))
social = int(input("enter your social mark:"))
if maths < 0 or maths > 100 or science < 0 or science > 100 or social < 0 or social > 100:
    print("invalid statement")
else:
    total = maths + science + social
    average = total/3
    print("Name: " + str(Name))
    print("total:" + str(total))
    print("average:" + str(average))
    if average >= 90:
        print("grade a")
    elif average >= 80:
        print("grade b")
    elif average >= 70:
        print("grade c")
    elif average >= 60:
        print("grade d")
    else:
        print("fail")
        if maths < 35 or science < 35 or social < 35:
            print("you are failed")
        else:
            print("you are passed")