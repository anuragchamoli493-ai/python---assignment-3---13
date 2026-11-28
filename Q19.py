# Question 19: Write a program to count the frequency of each character in a string.

text = "hello world"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] = frequency[ch] + 1
    else:
        frequency[ch] = 1

print("String:", text)
print("Character frequencies:")
for char in frequency:
    print(f"'{char}': {frequency[char]}")
