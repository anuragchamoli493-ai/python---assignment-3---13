# Question 5: Write a program to check whether a given string is a palindrome.

text = input("Enter a word/string: ")

# A palindrome reads the same backwards
if text.lower() == text[::-1].lower():
    print(text, "is a PALINDROME.")
else:
    print(text, "is NOT a palindrome.")
