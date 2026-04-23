
my_list = [10, 20, 30, 40, 50, 60, 70]
print("original list:", my_list)

# slicing
print("\n--- list slicing ---")
print("first 3 elements:", my_list[0:3])
print("last 2 elements:", my_list[-2:])
print("from index 2 to 5:", my_list[2:5])
print("every 2nd element:", my_list[::2])
print("reversed list:", my_list[::-1])

# list manipulation
print("\n--- list manipulation ---")

# append - adds at end
my_list.append(80)
print("after append(80):", my_list)

# insert - adds at specific position
my_list.insert(0, 5)  # insert 5 at index 0
print("after insert(0, 5):", my_list)

# remove - removes first occurance of value
my_list.remove(30)
print("after remove(30):", my_list)

# pop - removes last element by default
popped = my_list.pop()
print("popped element:", popped)
print("after pop:", my_list)

# sort
my_list.sort()
print("after sort:", my_list)

# length
print("length of list:", len(my_list))
