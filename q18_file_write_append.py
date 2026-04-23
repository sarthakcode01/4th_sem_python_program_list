# Q18. program to write and append data to a file

# writing to a file (this will overwrite if file already exists)
print("--- writing to file ---")
f = open("myfile.txt", "w")
f.write("Hello this is first line\n")
f.write("This is second line\n")
f.write("This is third line\n")
f.close()
print("data written to myfile.txt")

# reading to verify
f = open("myfile.txt", "r")
print("file content after write:")
print(f.read())
f.close()

# appending to file (this adds to end, not overwrite)
print("--- appending to file ---")
f = open("myfile.txt", "a")
f.write("This line is appended\n")
f.write("This is also appended\n")
f.close()
print("data appended to myfile.txt")

# reading again to verify
f = open("myfile.txt", "r")
print("file content after append:")
print(f.read())
f.close()

# writelines - writing list of strings
print("--- using writelines ---")
f = open("myfile2.txt", "w")
lines = ["line one\n", "line two\n", "line three\n"]
f.writelines(lines)
f.close()

f = open("myfile2.txt", "r")
print("myfile2.txt content:")
print(f.read())
f.close()
