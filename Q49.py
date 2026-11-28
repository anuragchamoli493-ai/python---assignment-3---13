# Question 49: Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

original_tuple = (10, 20, 30)
print("Original tuple:", original_tuple)
print("Tuples are immutable; we cannot do original_tuple[0] = 99")

# Creating a new modified tuple using concatenation
new_tuple = (99,) + original_tuple[1:]
print("Modified new tuple created by concatenation:", new_tuple)
