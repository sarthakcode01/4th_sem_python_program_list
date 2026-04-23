# Q11. program to count frequency of characters in a string

s = input("enter a string: ")

# using a dictionary to store frequency
freq = {}

for ch in s:
    if ch in freq:
        freq[ch] = freq[ch] + 1
    else:
        freq[ch] = 1

print("\ncharacter frequencies:")
for key in freq:
    print("'", key, "' appears", freq[key], "times")
