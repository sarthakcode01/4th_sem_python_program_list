
# functions for string operations
def string_reverse(s):
    return s[::-1]

def string_uppercase(s):
    return s.upper()

def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"
    for ch in s:
        if ch in vowels:
            count = count + 1
    return count

def is_palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

# functions for list operations
def find_largest(lst):
    largest = lst[0]
    for i in lst:
        if i > largest:
            largest = i
    return largest

def find_sum(lst):
    total = 0
    for i in lst:
        total = total + i
    return total

def remove_duplicates(lst):
    new_list = []
    for item in lst:
        if item not in new_list:
            new_list.append(item)
    return new_list


# main program - calling the functions
print("=== STRING OPERATIONS ===")
my_string = "Hello World"
print("original:", my_string)
print("reversed:", string_reverse(my_string))
print("uppercase:", string_uppercase(my_string))
print("vowel count:", count_vowels(my_string))

word = "madam"
print(word, "is palindrome?", is_palindrome(word))

word2 = "hello"
print(word2, "is palindrome?", is_palindrome(word2))

print("\n=== LIST OPERATIONS ===")
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print("list:", numbers)
print("largest:", find_largest(numbers))
print("sum:", find_sum(numbers))
print("without duplicates:", remove_duplicates(numbers))
