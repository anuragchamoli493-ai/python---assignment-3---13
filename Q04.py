# Question 4: Write a program to reverse a string without using built-in reverse functions.

text = input("Enter a string to reverse: ")

reversed_text = ""
for char in text:
    reversed_text = char + reversed_text

print("Original string:", text)
print("Reversed string:", reversed_text)
