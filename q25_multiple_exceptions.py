# Q25. program demonstrating multiple exceptions handling

print("--- multiple exceptions demo ---")

def perform_operation(a, b, operation):
    try:
        if operation == "divide":
            result = a / b
            print("result:", result)
        elif operation == "index":
            my_list = [10, 20, 30]
            print("element:", my_list[a])
        elif operation == "convert":
            num = int(a)
            print("converted:", num)
        elif operation == "file":
            f = open(a, "r")
            print(f.read())
            f.close()
            
    except ZeroDivisionError:
        print("Exception: ZeroDivisionError - cannot divide by zero")
    except IndexError:
        print("Exception: IndexError - list index is out of range")
    except ValueError:
        print("Exception: ValueError - invalid value for conversion")
    except FileNotFoundError:
        print("Exception: FileNotFoundError - file does not exist")
    except TypeError:
        print("Exception: TypeError - wrong type of argument")

# testing different exceptions
print("\ntest 1 - division by zero:")
perform_operation(10, 0, "divide")

print("\ntest 2 - index error:")
perform_operation(10, 0, "index")

print("\ntest 3 - value error:")
perform_operation("abc123", 0, "convert")

print("\ntest 4 - file not found:")
perform_operation("nofile.txt", 0, "file")

print("\ntest 5 - normal division:")
perform_operation(10, 2, "divide")

# catching multiple exceptions in one line
print("\n--- catching multiple in one except ---")
try:
    x = int("hello")
except (ValueError, TypeError) as e:
    print("caught:", type(e).__name__, "-", e)
