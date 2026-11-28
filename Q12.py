# Question 12: Write a program to find the first and last occurrence of a character using string methods.

text = "programming with python"
target = 'p'

first_pos = text.find(target)
last_pos = text.rfind(target)

print("String:", text)
print(f"First occurrence of '{target}' is at index:", first_pos)
print(f"Last occurrence of '{target}' is at index:", last_pos)
