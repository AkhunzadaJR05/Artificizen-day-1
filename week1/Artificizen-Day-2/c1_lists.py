# Lists - indexing, slicing, methods, list comprehensions

fruits = ["apple", "banana", "mango", "orange", "grapes"]

# indexing
print(fruits[0])       # first element
print(fruits[-1])      # last element

# slicing
print(fruits[1:3])     # index 1 and 2
print(fruits[:2])      # first two
print(fruits[2:])      # from index 2 onwards
print(fruits[::2])     # every second element

# common methods
fruits.append("kiwi")          # add to end
print(fruits)

fruits.insert(1, "strawberry") # insert at index
print(fruits)

fruits.remove("banana")        # remove by value
print(fruits)

popped = fruits.pop()          # removes and returns last
print("popped:", popped)

fruits.sort()
print("sorted:", fruits)

fruits.reverse()
print("reversed:", fruits)

print("length:", len(fruits))
print("mango index:", fruits.index("mango"))
print("apple count:", fruits.count("apple"))

# list comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [n ** 2 for n in numbers]
print("squares:", squares)

even_squares = [n ** 2 for n in numbers if n % 2 == 0]
print("even squares:", even_squares)
