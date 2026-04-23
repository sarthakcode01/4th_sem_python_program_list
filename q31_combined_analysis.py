# Q31. program combining numpy, pandas, and matplotlib for simple data analysis

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv

print("=== STUDENT MARKS DATA ANALYSIS ===")

# creating dataset
with open("marks_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["student", "math", "science", "english", "computer"])
    writer.writerow(["Rahul",   78, 85, 70, 90])
    writer.writerow(["Priya",   92, 88, 95, 85])
    writer.writerow(["Amit",    65, 72, 60, 70])
    writer.writerow(["Neha",    88, 90, 82, 95])
    writer.writerow(["Ravi",    74, 68, 75, 80])
    writer.writerow(["Sonia",   95, 92, 88, 98])
    writer.writerow(["Kiran",   55, 60, 65, 58])
    writer.writerow(["Suresh",  80, 75, 72, 85])

# PANDAS - reading and basic analysis
df = pd.read_csv("marks_data.csv")
print("\noriginal data:")
print(df)

# NUMPY - numerical calculations
subjects = ["math", "science", "english", "computer"]
print("\n--- NUMPY ANALYSIS ---")

for subject in subjects:
    marks_array = np.array(df[subject])
    print(f"\n{subject}:")
    print("  mean:", round(np.mean(marks_array), 2))
    print("  std deviation:", round(np.std(marks_array), 2))
    print("  max:", np.max(marks_array))
    print("  min:", np.min(marks_array))

# calculating total and percentage using numpy
df["total"] = df[subjects].sum(axis=1)
df["percentage"] = (df["total"] / 400) * 100  # 400 is total marks

# adding grade column using pandas
def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "D"

df["grade"] = df["percentage"].apply(get_grade)

print("\n--- FINAL RESULT ---")
print(df[["student", "total", "percentage", "grade"]])

# MATPLOTLIB - visualization
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle("Student Marks Analysis", fontsize=16)

# 1. Bar chart - total marks per student
axes[0, 0].bar(df["student"], df["total"], color="steelblue")
axes[0, 0].set_title("Total Marks per Student")
axes[0, 0].set_xlabel("Student")
axes[0, 0].set_ylabel("Total Marks")
axes[0, 0].tick_params(axis="x", rotation=45)

# 2. Line chart - subject averages
subject_avgs = [df[s].mean() for s in subjects]
axes[0, 1].plot(subjects, subject_avgs, marker="o", color="green", linewidth=2)
axes[0, 1].set_title("Average Marks by Subject")
axes[0, 1].set_xlabel("Subject")
axes[0, 1].set_ylabel("Average Marks")
axes[0, 1].set_ylim(0, 100)
axes[0, 1].grid(True)

# 3. Bar chart - percentage of students
axes[1, 0].barh(df["student"], df["percentage"], color="orange")
axes[1, 0].set_title("Percentage of Each Student")
axes[1, 0].set_xlabel("Percentage")
axes[1, 0].axvline(x=75, color="red", linestyle="--", label="75% line")
axes[1, 0].legend()

# 4. Grade distribution
grade_counts = df["grade"].value_counts()
axes[1, 1].bar(grade_counts.index, grade_counts.values, color=["gold", "silver", "brown", "gray"])
axes[1, 1].set_title("Grade Distribution")
axes[1, 1].set_xlabel("Grade")
axes[1, 1].set_ylabel("Number of Students")

plt.tight_layout()
plt.savefig("data_analysis.png")
plt.close()

print("\nanalysis graph saved as data_analysis.png")
print("\n=== ANALYSIS COMPLETE ===")
