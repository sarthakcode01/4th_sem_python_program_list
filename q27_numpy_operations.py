# Q27. program using numpy to perform array operations (creation, indexing, arithmetic)

import numpy as np

print("--- ARRAY CREATION ---")

# creating arrays
arr1 = np.array([1, 2, 3, 4, 5])
print("1D array:", arr1)

arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("2D array:\n", arr2)

# special arrays
zeros = np.zeros((3, 3))
print("\nzeros array:\n", zeros)

ones = np.ones((2, 4))
print("ones array:\n", ones)

arange_arr = np.arange(0, 20, 2)  # like range but for numpy
print("arange(0,20,2):", arange_arr)

print("\n--- ARRAY INDEXING ---")
arr = np.array([10, 20, 30, 40, 50])
print("array:", arr)
print("first element:", arr[0])
print("last element:", arr[-1])
print("slicing arr[1:4]:", arr[1:4])

# 2d indexing
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\nmatrix:\n", matrix)
print("element at row 1 col 2:", matrix[1][2])
print("first row:", matrix[0])
print("second column:", matrix[:, 1])  # this one is cool

print("\n--- ARITHMETIC OPERATIONS ---")
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print("a:", a)
print("b:", b)
print("a + b:", a + b)
print("a - b:", a - b)
print("a * b:", a * b)
print("b / a:", b / a)
print("a ** 2:", a ** 2)
print("sqrt(b):", np.sqrt(b))

print("\n--- ARRAY PROPERTIES ---")
print("shape:", matrix.shape)
print("size:", matrix.size)
print("dimensions:", matrix.ndim)
print("sum of all:", np.sum(matrix))
print("mean:", np.mean(matrix))
print("max:", np.max(matrix))
print("min:", np.min(matrix))
