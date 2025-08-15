import numpy as np

# 1. Create an array consisting of linearly spaced elements between 0 to 9
# Using np.arange for integer steps
original_array = np.arange(10)
print(f"1. Original array: {original_array}")

# 2. Replace all odd numbers in this array with -1 without modifying the original array
# Create a copy to avoid modifying the original
modified_array = original_array.copy()
modified_array[modified_array % 2 != 0] = -1
print(f"2. Array with odd numbers replaced: {modified_array}")

# 3. Create a new array that contains the original 1-dimensional array converted into a 2-dimensional array, with two rows
# Reshape the original array into a 2x5 2D array
two_d_array = original_array.reshape(2, 5)
print(f"3. 2-dimensional array: \n{two_d_array}")

# 4. Iterate through the original array and find out sum of all events (elements)
sum_of_elements = np.sum(original_array)
print(f"4. Sum of all elements in the original array: {sum_of_elements}")