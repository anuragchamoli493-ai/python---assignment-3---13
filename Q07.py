# Question 7: Write a program to count the number of digits, alphabets and special characters in a string.

text = input("Enter a string: ")

alphabets = 0
digits = 0
special = 0

for char in text:
    if char.isalpha():
        alphabets = alphabets + 1
    elif char.isdigit():
        digits = digits + 1
    elif not char.isspace():
        special = special + 1

print("Alphabets:", alphabets)
print("Digits:", digits)
print("Special characters:", special)
