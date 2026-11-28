# Question 47: Write a program to count the occurrences of a given element in a tuple using count().

numbers = (13, 20, 13, 40, 13, 50, 60)
target = 13

# Using count() method on tuple
occurrences = numbers.count(target)

print("Tuple:", numbers)
print(f"Count of {target} in tuple: {occurrences}")
