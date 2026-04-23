
s = "Hello World"
print("original string:", s)

# slicing
print("\n--- slicing ---")
print("first 5 characters:", s[0:5])
print("from index 6 to end:", s[6:])
print("last 3 characters:", s[-3:])
print("every 2nd character:", s[::2])

# concatenation - joining strings
print("\n--- concatenation ---")
s1 = "Hello"
s2 = " Python"
s3 = s1 + s2
print("s1 + s2 =", s3)

# repeating string
print("s1 repeated 3 times:", s1 * 3)

# reversing
print("\n--- reversing ---")
rev = s[::-1]  # this trick we learned from sir
print("reversed string:", rev)

# some other useful string operations
print("\n--- other operations ---")
print("uppercase:", s.upper())
print("lowercase:", s.lower())
print("length:", len(s))
print("replace Hello with Hi:", s.replace("Hello", "Hi"))
