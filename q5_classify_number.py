
num = int(input("enter a number: "))

# using nested if as asked in question
if num >= 0:
    if num == 0:
        print("the number is zero")
    else:
        print("the number is positive")
else:
    if num < 0:   # this condition is always true here but writing it anyway
        print("the number is negative")
