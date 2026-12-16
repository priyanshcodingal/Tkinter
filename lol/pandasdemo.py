import pandas as pd

print("STUDENT REPORT CARD ANALYSER")

data = {
    "Name":["aarav", "Priya", "Rohan", "Sneha", "Kiran",

"Meera", "Arjun", "Divya", "Rahul", "Ananya",

"Vikram", "Pooja", "Siddharth", "Riya", "Aditya",

"Nisha", "Kabir", "Tanya", "Ishaan", "Simran"],
    "Math": [1,45,72,91,38,65,88,54,76,93,42,79,85,100,70,55,88,47,82,95],

"Science": [1,52,68,88,41,71,82,49,80,89,39,74,90,100,65,60,85,50,77,91],

"English": [1,61,74,85,55,68,79,62,71,87,48,80,83,100,73,63,76,58,69,92],

"History": [1,58,65,80,42,72,77,55,68,84,44,76,88,100,67,59,80,52,72,88],

"CS": [1,48,80,94,35,63,95,57,85,96,40,82,92,100,78,61,90,44,88,97]
}

df = pd.DataFrame(data)
print("="*10,"original data","="*10)
print(df)

subject=["Math","Science","English","History","CS"]

df["total"] = df[subject].sum(axis=1)
df["average"]=df["total"]/5

def get_grade(avg):
    if avg >=90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 35:
        return "D"
    else:
        return "F"

df["Grade"]=df["average"].apply(get_grade)
df["Status"] = "PASS"
for i in range(len(df)):
    for j in subject:
        if df.loc[i,j]<40:
            df.loc[i,"Status"] = "FAIL"

print("STUDENT REPORT CARD")
print(df[["Name","total","average","Grade","Status"]].to_string(index=False))