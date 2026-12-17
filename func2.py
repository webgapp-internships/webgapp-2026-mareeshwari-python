def grade(name, mark):
    if mark > 80:
        return "distinction"
    elif mark > 60:
        return "pass"
    else:
        return "fail"
    print(f"{name}: {grade(name, mark)}")

print("mareesh:", grade("mareesh", 90))
print("Aathi:", grade("Aathi", 70))
print("arun:", grade("arun", 45))


