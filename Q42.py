# Question 42: Write a program to count the frequency of a given element in a list.

numbers = [10, 20, 13, 30, 13, 40, 13, 50]
target = 13

# Using count() method
frequency = numbers.count(target)

print("List:", numbers)
print(f"The number {target} appears {frequency} times.")
