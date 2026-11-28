# Question 20: Write a program to demonstrate string formatting using the format() method and f-strings.

student_name = "Anurag Chamoli"
roll = 13
marks = 88.5

# Using .format() method
msg1 = "Student {} with Roll No {} secured {}% marks.".format(student_name, roll, marks)

# Using f-string
msg2 = f"Student {student_name} with Roll No {roll} secured {marks}% marks."

print("Using format():", msg1)
print("Using f-string:", msg2)
