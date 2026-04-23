
# break - stops the loop completely
print("--- break example ---")
print("printing numbers until we find 5")
for i in range(1, 11):
    if i == 5:
        print("found 5! stopping loop")
        break
    print(i)

# continue - skips current iteration and goes to next
print("\n--- continue example ---")
print("printing all numbers except even numbers")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # skip even numbers
    print(i)

# pass - does nothing, just a placeholder
print("\n--- pass example ---")
for i in range(1, 6):
    if i == 3:
        pass  # i dont know what to do here so just pass
    print(i)

print("\nnotice: pass doesnt skip the print, it just does nothing")
