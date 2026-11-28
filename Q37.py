# Question 37: Write a program to find the second-largest element in a list.

numbers = [34, 12, 89, 78, 89, 23, 67]
print("List:", numbers)

# Removing duplicates using set, then sorting
unique_numbers = sorted(list(set(numbers)))

# The second last element is the second largest
second_largest = unique_numbers[-2]
print("Second-largest element is:", second_largest)
