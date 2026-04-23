# Q29. program using pandas to filter and group data

import pandas as pd
import csv

# creating sample data again (so this program works independently)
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

df = pd.read_csv("students_data.csv")
print("original data:")
print(df)

# --- FILTERING ---
print("\n--- FILTERING ---")

# students with marks above 80
print("\nstudents with marks > 80:")
high_marks = df[df["marks"] > 80]
print(high_marks)

# students from Bhopal
print("\nstudents from Bhopal:")
bhopal_students = df[df["city"] == "Bhopal"]
print(bhopal_students)

# multiple conditions - marks > 70 AND city is Bhopal
print("\nmarks > 70 AND city = Bhopal:")
filtered = df[(df["marks"] > 70) & (df["city"] == "Bhopal")]
print(filtered)

# using isin - students from Bhopal or Indore
print("\nstudents from Bhopal or Indore:")
multi_city = df[df["city"].isin(["Bhopal", "Indore"])]
print(multi_city)

# --- GROUPING ---
print("\n--- GROUPING ---")

# group by city and find average marks
print("\naverage marks by city:")
city_avg = df.groupby("city")["marks"].mean()
print(city_avg)

# group by subject
print("\nstatistics by subject:")
subject_group = df.groupby("subject")["marks"].agg(["mean", "max", "min", "count"])
print(subject_group)

# sorting data
print("\n--- SORTING ---")
print("sorted by marks (highest first):")
sorted_df = df.sort_values("marks", ascending=False)
print(sorted_df[["name", "marks"]])
