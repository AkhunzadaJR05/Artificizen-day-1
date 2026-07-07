# Q3 - find duplicate elements in a list using a set

numbers = [1, 3, 5, 3, 7, 1, 9, 5, 2, 7]

seen = set()
duplicates = set()

for n in numbers:
    if n in seen:
        duplicates.add(n)
    else:
        seen.add(n)

print("List:", numbers)
print("Duplicates:", duplicates)
