import pandas as pd
data = { 
    "Name" :["mareesh", "aathi", "fathima", "arun"],
    "Marks":  [88,98,78,75],
    "City": ["madurai", "selam", "chennai", "trichy"]}
df = pd.DataFrame(data)
print("-------full table------")
print(df)
print("student who passed (marks>=40)")
passed = df[df["Marks"] >= 40]
print(passed)
df["Result"] = df["Marks"].apply(lambda m: "Pass" if m >= 40 else "Fail")
print("\n--- With Result Column ---")
print(df)