# Question 45: Write a program to demonstrate the use of append(), extend() and insert() methods.

my_list = [10, 20]
print("Initial list:", my_list)

# append() adds single element at end
my_list.append(30)
print("After append(30):", my_list)

# extend() adds multiple elements from another list
my_list.extend([40, 50])
print("After extend([40, 50]):", my_list)

# insert() adds element at specified index
my_list.insert(1, 15)
print("After insert(1, 15):", my_list)
