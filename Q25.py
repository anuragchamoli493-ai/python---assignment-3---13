# Question 25: Write a program to check whether two strings are equal, ignoring their case.

str1 = "Anurag Chamoli"
str2 = "ANURAG CHAMOLI"

print("String 1:", str1)
print("String 2:", str2)

# Converting both to lowercase for case-insensitive comparison
if str1.lower() == str2.lower():
    print("Both strings are EQUAL (ignoring case).")
else:
    print("The strings are NOT equal.")
