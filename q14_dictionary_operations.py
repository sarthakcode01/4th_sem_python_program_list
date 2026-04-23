
# creating a dictionary
student = {"name": "Priya", "age": 20, "marks": 78}
print("original dictionary:", student)

# add new key-value pair
print("\n--- adding ---")
student["city"] = "Bhopal"
student["branch"] = "BCA"
print("after adding city and branch:", student)

# update existing value
print("\n--- updating ---")
student["marks"] = 85
student["age"] = 21
print("after updating marks and age:", student)

# delete operations
print("\n--- deleting ---")

# del keyword
del student["city"]
print("after deleting city:", student)

# pop method - also returns the deleted value
removed = student.pop("branch")
print("removed value:", removed)
print("after pop:", student)

# other useful dictionary methods
print("\n--- other operations ---")
print("keys:", student.keys())
print("values:", student.values())
print("items:", student.items())

# check if key exists
if "name" in student:
    print("name exists in dictionary")

# get method (safer than direct access)
print("get marks:", student.get("marks"))
print("get phone (not exist):", student.get("phone", "not found"))
