""" 
This program ask input for two matrices of compatible dimensions and 
perform operations such as add, subtract and multiply using NumPy. 
It ensure that dimension compatibility is validated before
performing operations and if sizes are mismatched raise exception.
"""
import numpy as np 

def take_input_matrix(name):
    """ Helper function to take matrix input form the user"""
    print(f"\n Enter details for {name} matrix: ")
    rows = int(input("Enter number of rows: ")) #taking row
    cols = int(input("Enter number of columns: "))

    print(f"Enter {rows} x {cols} matrix elements row by row (space separated) : ")
    matrix = []
    for i in range (rows):
        row = list(map(int, input(f"Row {i+1}: ").strip().split()))
        if len(row) != cols: 
            raise ValueError(f"Expected {cols} elements, but got {len(row)}")
        matrix.append(row)
    return np.array(matrix)

#main program 
print("=== Matrix Operations using NumPy ===\n")

try: 
    #input for two matices 
    matrix1 = take_input_matrix("First")
    matrix2 = take_input_matrix("Second")

    print("\n Matrix 1: ")
    print(matrix1)
    print("\n Matrix 2: ")
    print(matrix2)

    #checking the dimensions 
    r1,c1 = matrix1.shape
    r2,c2 = matrix2.shape 

    print(f"\n Dimensions: Matrix1 = {r1}x{c1}, Matrix2 = {r2}x{c2} ")

    #performing addition only if shape is same 
    if matrix1.shape == matrix2.shape: 
        print("\n--- Addition Result ---")
        addition= np.add(matrix1, matrix2)
        print(addition)
    else: 
        print("\nAddition not posssible: Matrices must have same dimensions.")

    #performing subtraction only if shape is same 
    if matrix1.shape == matrix2.shape: 
        print("\n --- Subtraction Result ---")
        subtraction = np.subtract(matrix1, matrix2)
        print(subtraction)
    else: 
        print("\nSubtraction not possible: Matrices must have same dimensions. ")

    #performing multiplication only if c1 == r2
    if c1 == r2: 
        print("\n--- Multiplication Result ---")
        multiplication = np.dot(matrix1, matrix2)
        print(multiplication)
    else:
        print(f"Multiplication not possible: Columns of matrix1 ({c1}) "
              f"must equal rows of matrix2 ({r2}) ")
        
except ValueError as ve: 
    print(f"\nInput Error: {ve}")
except Exception as e: 
    print(f"\nAn unexpected error occureed : {e}")


