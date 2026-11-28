# Question 48: Write a program to demonstrate tuple concatenation, repetition and slicing.

t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenation (+)
t_combined = t1 + t2
print("Concatenation (t1 + t2):", t_combined)

# Repetition (*)
t_repeat = t1 * 2
print("Repetition (t1 * 2)    :", t_repeat)

# Slicing
print("Slicing (t_combined[1:4]):", t_combined[1:4])
