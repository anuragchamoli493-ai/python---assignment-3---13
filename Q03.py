# Question 3: Write a program to count vowels and consonants separately in a string.

text = input("Enter a string: ")

vowels = 0
consonants = 0

for char in text:
    if char.isalpha():
        if char.lower() in ['a', 'e', 'i', 'o', 'u']:
            vowels = vowels + 1
        else:
            consonants = consonants + 1

print("Vowels count:", vowels)
print("Consonants count:", consonants)
