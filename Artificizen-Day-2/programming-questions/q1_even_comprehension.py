# Q1 - extract all even numbers using list comprehension

numbers = [3, 8, 15, 22, 7, 40, 11, 6, 19, 14]

evens = [n for n in numbers if n % 2 == 0]

print("Original:", numbers)
print("Even numbers:", evens)
