# Q26. program using finally and custom exceptions

# finally block always runs even if exception occurs

print("--- finally demo ---")

def divide(a, b):
    try:
        print("trying to divide...")
        result = a / b
        print("result:", result)
    except ZeroDivisionError:
        print("caught exception: cannot divide by zero")
    finally:
        print("finally block executed!! (always runs)")  # always executes

divide(10, 2)   # normal case
print()
divide(10, 0)   # exception case

print()
print("see! finally ran in both cases")

# custom exception - creating our own exception class
print("\n--- custom exception demo ---")

class AgeError(Exception):
    def __init__(self, age, message="Age must be between 0 and 120"):
        self.age = age
        self.message = message
        super().__init__(self.message)

class NegativeMarksError(Exception):
    def __init__(self, marks):
        self.marks = marks
        super().__init__(f"Marks cannot be negative: {marks}")


def validate_student(age, marks):
    try:
        if age < 0 or age > 120:
            raise AgeError(age)
        if marks < 0:
            raise NegativeMarksError(marks)
        print("student details valid! age:", age, "marks:", marks)
    except AgeError as e:
        print("AgeError caught:", e, "| given age was:", e.age)
    except NegativeMarksError as e:
        print("NegativeMarksError caught:", e, "| given marks:", e.marks)
    finally:
        print("validation check done for age:", age, "marks:", marks)
        print()

validate_student(20, 85)      # valid
validate_student(150, 85)     # invalid age
validate_student(20, -10)     # invalid marks
