# Q20. program to demonstrate file pointer operations using seek()

# create a file first
f = open("pointer_demo.txt", "w")
f.write("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
f.close()

f = open("pointer_demo.txt", "r")

# tell() gives current position of pointer
print("initial position:", f.tell())

# read 5 characters
data = f.read(5)
print("read 5 chars:", data)
print("position after reading 5:", f.tell())

# seek(0) - go back to beginning
f.seek(0)
print("position after seek(0):", f.tell())
print("read again:", f.read(5))

# seek to specific position
f.seek(10)
print("\nposition set to 10")
print("read from position 10:", f.read(5))

# seek from current position (whence=1)
# this doesnt work in text mode in python only in binary mode
# so we use absolute position

f.seek(0, 2)  # go to end of file (whence=2 means from end)
print("\nposition at end:", f.tell())

f.seek(0)  # go back to start
full = f.read()
print("full content:", full)

f.close()
print("\nseek() helps us jump to any position in file!")
