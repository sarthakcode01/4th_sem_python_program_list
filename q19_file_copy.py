
# first create a source file
f = open("source.txt", "w")
f.write("This is the source file\n")
f.write("We will copy this to destination file\n")
f.write("Line 3 here\n")
f.write("Last line\n")
f.close()

print("source.txt created")

# now copy from source to destination
source = open("source.txt", "r")
destination = open("destination.txt", "w")

# read all content from source and write to destination
content = source.read()
destination.write(content)

source.close()
destination.close()

print("file copied successfully!")

# verify by reading destination file
print("\ncontent of destination.txt:")
f = open("destination.txt", "r")
print(f.read())
f.close()

# another way - copy line by line
print("--- copying line by line method ---")
source = open("source.txt", "r")
destination2 = open("destination2.txt", "w")

for line in source:
    destination2.write(line)

source.close()
destination2.close()

print("destination2.txt created")
f = open("destination2.txt", "r")
print(f.read())
f.close()
