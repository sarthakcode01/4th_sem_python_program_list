
# integer type
a = 10
b = 25
print("a =", a)
print("b =", b)
print("type of a =", type(a))
print("type of b =", type(b))

# float type
x = 3.14
y = 2.0
print("x =", x)
print("type of x =", type(x))

# doing some operations
print("a + b =", a + b)
print("x + y =", x + y)

# type conversion
# int to float
c = float(a)
print("a converted to float =", c)
print("type is now =", type(c))

# float to int (this removes the decimal part i think)
d = int(x)
print("x converted to int =", d)
print("type =", type(d))

# string to int
s = "100"
num = int(s)
print("string 100 converted to int =", num)
print("now we can add:", num + 5)

# int to string
n = 55
st = str(n)
print("int to string:", st)
print("type:", type(st))
