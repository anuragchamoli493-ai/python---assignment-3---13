# Question 30: Write a program to count the number of even and odd elements in a list.

numbers = [12, 7, 19, 24, 33, 40, 55, 68]

even_count = 0
odd_count = 0

for n in numbers:
    if n % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1

print("List:", numbers)
print("Even numbers count:", even_count)
print("Odd numbers count :", odd_count)
