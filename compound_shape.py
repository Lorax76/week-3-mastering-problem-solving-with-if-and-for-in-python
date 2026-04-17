# compound_shape.py
# author: A.N. Other
# date: September 2016

# getting user inputs
a = int(input("Please enter the length of a\n"))
b = int(input("Please enter the length of b\n"))

# working out the 2 parts
total_area = b* a + a ** 2

# output
print("The area of your shape is", total_area, "\n")

# Testing
'''
Expected results:

a = 1, b = 4  -> output = 1
a = 3, b = 13 -> output = 4
'''
