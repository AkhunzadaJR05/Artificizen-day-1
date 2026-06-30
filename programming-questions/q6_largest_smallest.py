# Q6 - find largest and smallest in a list without min()/max()

numbers = [12, 45, 2, 67, 34, 1, 90, 23]

largest = numbers[0]
smallest = numbers[0]

for n in numbers:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n

print("List:", numbers)
print("Largest:", largest)
print("Smallest:", smallest)
