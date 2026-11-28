# Question 34: Write a program to delete an element from a specified index using pop().

languages = ["Python", "Java", "C++", "C", "JavaScript"]
print("Before pop:", languages)

# pop(2) removes and returns element at index 2 ('C++')
removed_item = languages.pop(2)

print("Removed element:", removed_item)
print("List after pop(2):", languages)
