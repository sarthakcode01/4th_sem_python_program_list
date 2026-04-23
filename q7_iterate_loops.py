
# iterating through a string
print("--- iterating through string ---")
my_string = "Hello"
for ch in my_string:
    print(ch)

# iterating through a list
print("\n--- iterating through list ---")
my_list = [10, 20, 30, 40, 50]
for item in my_list:
    print(item)

# iterating through dictionary
print("\n--- iterating through dictionary ---")
my_dict = {"name": "Amit", "age": 21, "city": "Bhopal"}

# printing only keys
print("keys:")
for key in my_dict:
    print(key)

# printing keys and values both
print("\nkeys and values:")
for key in my_dict:
    print(key, ":", my_dict[key])

# another way using .items()
print("\nusing .items() method:")
for k, v in my_dict.items():
    print(k, "->", v)
