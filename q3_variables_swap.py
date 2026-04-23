
# simple variable assignment
name = "Rahul"
age = 20
marks = 85.5

print("Name:", name)
print("Age:", age)
print("Marks:", marks)

# multiple assignment in one line
p = q = r = 0
print("p =", p, "q =", q, "r =", r)

# different values in one line
x, y, z = 10, 20, 30
print("x =", x, "y =", y, "z =", z)

# swapping values
a = 5
b = 10
print("\nbefore swapping: a =", a, "b =", b)

# method 1 - using temp variable (the traditional way)
temp = a
a = b
b = temp
print("after swapping (method 1): a =", a, "b =", b)

# reset values
a = 5
b = 10

# method 2 - python trick (no temp needed!!)
a, b = b, a
print("after swapping (method 2): a =", a, "b =", b)
