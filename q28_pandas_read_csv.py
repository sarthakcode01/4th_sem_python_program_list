# Q28. program using pandas to read a CSV file and perform basic analysis

import pandas as pd

# first create a sample csv file (in real case we would have actual file)
import csv

with open("students_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "marks", "city", "subject"])
    writer.writerow(["Rahul", 20, 85, "Bhopal", "Math"])
    writer.writerow(["Priya", 21, 92, "Indore", "Science"])
    writer.writerow(["Amit", 22, 67, "Gwalior", "Math"])
    writer.writerow(["Neha", 20, 88, "Bhopal", "English"])
    writer.writerow(["Ravi", 23, 74, "Jabalpur", "Science"])
    writer.writerow(["Sonia", 21, 95, "Indore", "Math"])
    writer.writerow(["Kiran", 22, 55, "Bhopal", "English"])
    writer.writerow(["Suresh", 20, 78, "Gwalior", "Science"])

print("csv file created!")

# read csv file
df = pd.read_csv("students_data.csv")

print("\n--- BASIC INFO ---")
print("shape of dataframe (rows, columns):", df.shape)
print("\ncolumn names:", list(df.columns))
print("\ndata types:\n", df.dtypes)

print("\n--- FIRST FEW ROWS ---")
print(df.head())

print("\n--- LAST FEW ROWS ---")
print(df.tail(3))

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

print("\n--- BASIC ANALYSIS ---")
print("average marks:", df["marks"].mean())
print("highest marks:", df["marks"].max())
print("lowest marks:", df["marks"].min())
print("total students:", len(df))

print("\ncity count:")
print(df["city"].value_counts())

print("\nsubject count:")
print(df["subject"].value_counts())
