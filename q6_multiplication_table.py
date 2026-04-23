
n = int(input("enter a number to print its table: "))

print("multiplication table of", n)
print("------------------------")

for i in range(1, 11):
    result = n * i
    print(n, "x", i, "=", result)
