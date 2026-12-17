import pandas as pd
data = { 
    "Name" :["mareesh", "aathi", "fathima", "arun"],
    "Marks":  [88,98,78,75],
    "City": ["madurai", "selam", "chennai", "trichy"]
    }
df = pd.DataFrame(data)
print("-------full table------")
print(df)
print("-----student details----")
for i in range(len(df)):
    print("Name:",df["Name"][i])
    print("Marks:",df["Marks"][i])
    print("City:", df["City"][i])
    if df["Marks"][i] >= 80:
        print("result: passed")
    else:
        print("result:failed")
        print("\n---student who passed (Marks) >= 50--")
        passed = df[df["Marks"]>= 50]
print(passed)
result = []
for i in range(len(df)):
    if df["Marks"][i] >=50:
        result.append("passed")
    else:
        result.append("failed")
        df["rasult"]
