# Question 14: Write a program to remove leading and trailing spaces from a string.

raw_string = "   Hello Python!   "

print("Original string with spaces :", repr(raw_string))
print("After strip() (both sides)  :", repr(raw_string.strip()))
print("After lstrip() (left side)  :", repr(raw_string.lstrip()))
print("After rstrip() (right side) :", repr(raw_string.rstrip()))
