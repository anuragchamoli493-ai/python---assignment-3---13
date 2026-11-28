# Question 22: Write a program to demonstrate the difference between raw strings and normal strings.

# Normal string interprets escape sequences
normal_str = "C:\\new_folder\\test\\assignment"

# Raw string prefixed with 'r' ignores escape sequences
raw_str = r"C:\\new_folder\\test\\assignment"

print("Normal string (interprets escape chars):")
print(repr(normal_str))

print("Raw string (keeps backslashes literal):")
print(raw_str)
