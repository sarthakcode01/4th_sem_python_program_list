# Q24. program to handle exceptions using try-except blocks

print("--- example 1: division by zero ---")
try:
    a = int(input("enter numerator: "))
    b = int(input("enter denominator: "))
    result = a / b
    print("result:", result)
except ZeroDivisionError:
    print("error: cannot divide by zero!")

print()
print("--- example 2: invalid input ---")
try:
    num = int(input("enter a number: "))
    print("you entered:", num)
except ValueError:
    print("error: please enter a valid number not letters!")

print()
print("--- example 3: list index out of range ---")
try:
    my_list = [1, 2, 3]
    index = int(input("enter index to access (0-2): "))
    print("element at index", index, ":", my_list[index])
except IndexError:
    print("error: index out of range!")
except ValueError:
    print("error: enter a valid integer!")

print("\nprogram continues after exception handling...")
