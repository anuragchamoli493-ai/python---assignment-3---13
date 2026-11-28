# Question 38: Write a program to remove duplicate elements from a list.

original_list = [1, 2, 2, 3, 4, 4, 4, 5, 1, 6]
print("Original list with duplicates:", original_list)

unique_list = []
for item in original_list:
    if item not in unique_list:
        unique_list.append(item)

print("List after removing duplicates:", unique_list)
