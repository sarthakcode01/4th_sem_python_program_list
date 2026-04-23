# Q30. program using matplotlib to plot line and bar graphs

import matplotlib.pyplot as plt

# --- LINE GRAPH ---
print("creating line graph...")

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [1500, 1800, 1200, 2100, 1900, 2400]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, color="blue", marker="o", linestyle="-", linewidth=2)
plt.title("Monthly Sales Data")
plt.xlabel("Month")
plt.ylabel("Sales (in Rs)")
plt.grid(True)  # adding grid makes it easier to read
plt.savefig("line_graph.png")
plt.close()
print("line graph saved as line_graph.png")

# --- BAR GRAPH ---
print("creating bar graph...")

subjects = ["Math", "Science", "English", "Hindi", "Computer"]
avg_marks = [78, 82, 70, 75, 88]

plt.figure(figsize=(8, 5))
plt.bar(subjects, avg_marks, color=["blue", "green", "red", "orange", "purple"])
plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)  # marks are out of 100
for i in range(len(subjects)):
    plt.text(i, avg_marks[i] + 1, str(avg_marks[i]), ha="center")  # labels on bars
plt.savefig("bar_graph.png")
plt.close()
print("bar graph saved as bar_graph.png")

# --- BOTH IN SAME FIGURE ---
print("creating combined figure...")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# line graph in first subplot
axes[0].plot(months, sales, color="blue", marker="o")
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Sales")
axes[0].grid(True)

# bar graph in second subplot
axes[1].bar(subjects, avg_marks, color="green")
axes[1].set_title("Subject Marks")
axes[1].set_xlabel("Subject")
axes[1].set_ylabel("Marks")

plt.tight_layout()  # so they dont overlap
plt.savefig("combined_graphs.png")
plt.close()
print("combined graph saved as combined_graphs.png")
print("done!")
