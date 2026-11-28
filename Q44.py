# Question 44: Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

original = [1, 2, 3]

# Direct assignment creates a reference (alias)
alias_list = original

# .copy() creates an independent copy
shallow_copy = original.copy()

# Modifying original
original.append(4)

print("Original list after append:", original)
print("Alias list (also changed)  :", alias_list)
print("Copied list (remains same) :", shallow_copy)
