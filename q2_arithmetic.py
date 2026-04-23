
a = int(input("enter first number: "))
b = int(input("enter second number: "))

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)

# division - we need to be careful if b is 0
if b == 0:
    print("cannot divide by zero!!")
else:
    print("Division =", a / b)
    print("Floor Division =", a // b)  # floor division removes decimal
    print("Modulus =", a % b)          # remainder

print("Exponent (a to the power b) =", a ** b)
