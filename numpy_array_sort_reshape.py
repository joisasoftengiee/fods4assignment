"""
This program create an array of random integer using NumPy, sort it and reshape it 
into matrix of valid dimensions using reshape(row, column) method is NumPy. for instance
array of 1 x 12 size, reshape it into 3 x 4 or 4 x 3. 
"""
import numpy as np 

#creating an array of 12 random integers (between 0 and 99)
random_array = np.random.randint(0, 100, size=12) 

print("Original random array (1 x 12 ) : ")
print(random_array)
print("\nShape: ", random_array.shape)

#sorting of an array 
sorted_array = np.sort(random_array)

print("\n Sorted Array: ")

#reshaping it into 3 x 4 matrix
reshaped_matrix = sorted_array.reshape(3, 4)

print("\n Reshaped into 3 x 4 matrix: ")
print(reshaped_matrix)
print("Shape: ", reshaped_matrix)

#showing that total elemts remains same after sorting and reshaping the random array. 
print(f"\nTotal elements before and after reshape: {random_array.size} -> {reshaped_matrix.size}")