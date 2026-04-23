# Q15. program to demonstrate built-in functions on list, string, and dictionary

# built-in functions on list
print("=== LIST BUILT-IN FUNCTIONS ===")
my_list = [5, 2, 8, 1, 9, 3, 7]
print("list:", my_list)
print("len():", len(my_list))
print("max():", max(my_list))
print("min():", min(my_list))
print("sum():", sum(my_list))
print("sorted():", sorted(my_list))       # returns new sorted list
print("reversed:", list(reversed(my_list)))  # need to convert to list
print("list is still:", my_list)          # original not changed

# built-in functions on string
print("\n=== STRING BUILT-IN FUNCTIONS ===")
my_str = "hello world python"
print("string:", my_str)
print("len():", len(my_str))
print("upper():", my_str.upper())
print("title():", my_str.title())
print("split():", my_str.split())
print("count 'o':", my_str.count("o"))
print("find 'world':", my_str.find("world"))
print("startswith 'hello':", my_str.startswith("hello"))
print("endswith 'python':", my_str.endswith("python"))
print("strip spaces:", "   hello   ".strip())

# built-in functions on dictionary
print("\n=== DICTIONARY BUILT-IN FUNCTIONS ===")
my_dict = {"a": 1, "b": 2, "c": 3, "d": 4}
print("dictionary:", my_dict)
print("len():", len(my_dict))
print("keys():", list(my_dict.keys()))
print("values():", list(my_dict.values()))
print("items():", list(my_dict.items()))
