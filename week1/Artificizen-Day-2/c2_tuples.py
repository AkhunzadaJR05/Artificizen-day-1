# Tuples - immutability, packing/unpacking, when to use

coordinates = (33.72, 73.04)   # Islamabad coordinates, makes sense as tuple
print(coordinates)
print(coordinates[0])    # indexing works same as list
print(coordinates[1])

# tuples are immutable - this would crash:
# coordinates[0] = 10   -> TypeError

# packing
person = "Ali", 25, "Lahore"    # no parentheses needed for packing
print(person)
print(type(person))

# unpacking
name, age, city = person
print(name, age, city)

# swap variables using tuple unpacking
a = 5
b = 10
a, b = b, a
print("a:", a, "b:", b)

# tuple with single element (common mistake)
x = (5)      # this is just an int
y = (5,)     # this is a tuple
print(type(x), type(y))

# when to prefer tuples over lists
# - fixed data that shouldn't change (rgb colors, coordinates, db records)
# - slightly faster than lists
# - can be used as dictionary keys (lists can't)

rgb_red = (255, 0, 0)
color_map = {rgb_red: "red"}
print(color_map)

# tuples also support some methods
t = (1, 2, 3, 2, 2, 4)
print("count of 2:", t.count(2))
print("index of 3:", t.index(3))
