
t = (10, 20, 30, 40, 50)
print("tuple:", t)
print("type:", type(t))

# accessing elements
print("\n--- accessing elements ---")
print("first element:", t[0])
print("last element:", t[-1])
print("slicing t[1:4]:", t[1:4])

# tuple operations
print("\n--- tuple operations ---")
print("length:", len(t))
print("max:", max(t))
print("min:", min(t))
print("sum:", sum(t))
print("count of 20:", t.count(20))
print("index of 30:", t.index(30))

# concatenation
t2 = (60, 70)
t3 = t + t2
print("t + t2:", t3)

# demonstrating immutability
print("\n--- immutability demo ---")
print("tuples cannot be changed after creation")
print("trying to change t[0] will give error:")
try:
    t[0] = 999  # this will give error
except TypeError as e:
    print("Error:", e)

print("\nso that is why tuples are called immutable!")
