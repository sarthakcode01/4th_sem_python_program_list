# Q17. program to read contents of a file using read(), readline(), readlines()
# first we need a sample file to read - creating one

# creating a sample file
f = open("sample.txt", "w")
f.write("This is line 1\n")
f.write("This is line 2\n")
f.write("This is line 3\n")
f.write("This is line 4\n")
f.write("This is line 5\n")
f.close()

print("sample.txt created successfully")
print()

# 1. read() - reads entire file at once
print("--- using read() ---")
f = open("sample.txt", "r")
content = f.read()
print(content)
f.close()

# 2. readline() - reads one line at a time
print("--- using readline() ---")
f = open("sample.txt", "r")
line1 = f.readline()
line2 = f.readline()
print("line 1:", line1, end="")
print("line 2:", line2, end="")
f.close()

print()

# 3. readlines() - reads all lines and returns a list
print("--- using readlines() ---")
f = open("sample.txt", "r")
lines = f.readlines()
print("all lines as list:", lines)
print()
print("printing each line:")
for i in range(len(lines)):
    print("line", i+1, ":", lines[i], end="")
f.close()
