# Question 2: Write a program to count the number of vowels in a given string.

text = input("Enter a string: ")

vowel_count = 0
for char in text:
    if char.lower() in ['a', 'e', 'i', 'o', 'u']:
        vowel_count = vowel_count + 1

print("Total number of vowels in string:", vowel_count)
