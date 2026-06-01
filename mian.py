import pandas as pd

data = pd.read_csv("titanicmk2.csv")

adult = data.loc[data["Age"] > 18, "Name"]
print(adult)

#slicing operatior

print(data.iloc[1:25,2:5])
print()
print(data.iloc[1:4,2])

data.iloc[0:6,2] = 'Alex'
data.to_csv("csv_doc.csv")

print(data.head(),"\n")

data["Test"] = data["Fare"] + 10

print(data.head(),"\n")

data["Test2"] = data["Fare"] * data["Pclass"]

print(data.head(),"\n")

data_renamed = data.rename(
    columns= {
        "Pclass" : "Passenger Class",
    }
)

print(data_renamed.info())
print(data["Age"].mean())

print(data.agg({
    "Age" : ["min","max","median"],
    "Fare":["min","max"]
}))

print(data["Pclass"].value_counts())

print(data[["Sex","Age"]].groupby("Sex").mean())

print(data.groupby("Sex")["Age"].mean())


#~-~-

print(data.groupby(["Sex","Pclass"])["Fare"].mean())

a = data.sort_values(by="Age")

print(a[["Name","Age"]])

b = data.sort_values(by="Age",ascending=False)
print(b[["Name","Age"]])

#~-~- 

data["Name_Lowercase"] = data["Name"].str.lower()

print(data.head())

data["Gender"] = data["Sex"].replace({"male":"M","female":"F"})
print(data.head(),"\n")

