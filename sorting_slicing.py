"""
This program takes a list of number as input from  user at least 12 elements. 
also it  will sort list and perform slicing operation to extract elements between index ranges
such as 3-6, 6-9, 4-10. 
"""
#taking input from user 
print("Enter atleast 12 numbers seperated by space: ")
my_input= input().strip()

#converting input string to list of integers
numbers = list(map(int,my_input.split()))


#ensuring at least 12 elements
if len(numbers) < 12: 
    print("Error: please enter at least 12 numbers: ")
else: 
    print("\nOriginal List: ", numbers)
    print("-"*50)

    #slicing opertaion to be performed: 
    print("Slicing Results: ")

    print("Elements from 3 to 6        : ", numbers[3:7]) #3-6
    print("Elements from index 6 to 9  : ", numbers[6:10]) #6-9
    print("Elements from index 4 to 10 : ", numbers[4:11]) #4-10

    print("First 5 elements            :", numbers[:5]) #first five elements 
    print("Last 5 elements             :", numbers[-5:]) #last five elements 

print("\n Slicing operations completed. ")

    

