# Question 6: Write a program to count uppercase and lowercase characters in a string.

text = input("Enter a string: ")

upper = 0
lower = 0

for char in text:
    if char.isupper():
        upper = upper + 1
    elif char.islower():
        lower = lower + 1

print("Uppercase letters count:", upper)
print("Lowercase letters count:", lower)
