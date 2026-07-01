# Sets - union, intersection, difference, symmetric difference

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# sets don't allow duplicates
nums = {1, 2, 2, 3, 3, 3}
print(nums)   # only unique values

# basic operations
print("union:", a | b)                  # all elements from both
print("intersection:", a & b)           # common elements
print("difference (a-b):", a - b)       # in a but not b
print("difference (b-a):", b - a)       # in b but not a
print("symmetric diff:", a ^ b)         # in either but not both

# same thing using methods
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

# adding/removing
a.add(10)
print(a)

a.discard(10)     # won't throw error if element doesn't exist
print(a)

# a.remove(99)   # this would throw KeyError if not found

# membership test (faster than list for large data)
print(3 in a)
print(99 in a)

# common use case - removing duplicates from a list
names = ["Ali", "Sara", "Ali", "Hina", "Sara", "Omar"]
unique_names = list(set(names))
print("unique names:", unique_names)

# checking subsets and supersets
x = {1, 2}
y = {1, 2, 3, 4}
print(x.issubset(y))    # True
print(y.issuperset(x))  # True
