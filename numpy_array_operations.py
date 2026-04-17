"""
This program generate NumPy array of numbers  eg [10,20,30,40,50]. 
perform sum , mean , largest and smallest value. 
"""
import numpy as np 

#create Numpy array 

numbers = np.array([10,20,30,40,50])


print("NumPy Arrays: ", numbers)
print('=' * 40)

#for calculating total sum of elemets 
total_sum= np.sum(numbers)
print(f"a) Total Sum of Elements        : {total_sum}")

#for calculating the mean value of an array 
mean_value = np.mean(numbers)
print(f"b) Mean  Value of the array     : {mean_value}")

#identifying largest and sammall value s
largest = np.max(numbers)
smallest = np.min(numbers)

print(f"c) Largest Value in the array   : {largest}")
print(f"d) Smallest Value in the array :  {smallest}")

print("\n" + "=" * 40)
print("All operations  are completed successfully.")

