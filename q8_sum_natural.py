
n = int(input("enter the value of N: "))

i = 1
total = 0

while i <= n:
    total = total + i
    i = i + 1  # dont forget to increment otherwise infinite loop!!

print("sum of first", n, "natural numbers is:", total)

# formula also gives same answer - just for checking
# formula = n*(n+1)//2
# print("by formula:", formula)
