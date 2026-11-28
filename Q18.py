# Question 18: Write a program to find the longest word in a given sentence using string operations.

sentence = "Computer science engineering develops advanced software applications"

words = sentence.split()
longest_word = words[0]

for w in words:
    if len(w) > len(longest_word):
        longest_word = w

print("Sentence:", sentence)
print("Longest word is:", longest_word, "(Length:", len(longest_word), ")")
