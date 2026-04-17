#Square.py
# author: A.N. Other
# date: September 2016

# Ask the user for the side length
side_j = input("Please enter the length of one side of the square\n\n")

# Validate and calculate
try:
    side_j = float(side_j) # allow decimals too
    if side_j < 0:
        print("Error: Side length cannot be negative.\n")
    else:
        print("\nThe area of your square is", side_j ** 2, "\n\n")
except ValueError:
    print("Invalid input. Please enter a number.\n")

# Testing
print("My assertions are:")
print("j = 5 output =", 5** 2)
print("j = 12 output =", 12 ** 2)
