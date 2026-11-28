# Question 41: Write a program to demonstrate list slicing with different index ranges.

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print("Original list:", numbers)
print("Slicing [2:6] (index 2 to 5) :", numbers[2:6])
print("Slicing [:4]  (first 4)      :", numbers[:4])
print("Slicing [6:]  (index 6 to end):", numbers[6:])
print("Slicing [::2] (every 2nd item):", numbers[::2])
print("Slicing [::-1](reversed)      :", numbers[::-1])
