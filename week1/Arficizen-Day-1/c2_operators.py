# Operators - arithmetic, comparison, logical, assignment, is vs ==

a = 10
b = 3

# arithmetic
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)

# comparison
print(a > b, a < b, a == b, a != b)

# logical
x = True
y = False
print(x and y, x or y, not x)

# assignment operators
c = 5
c += 3
print(c)
c -= 2
print(c)
c *= 4
print(c)

# is vs ==
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(list1 == list2)   # True, same values
print(list1 is list2)   # False, different objects in memory
print(list1 is list3)   # True, same object

# common mistake students make - using = instead of ==
# if a = b:   this is a syntax error, should be if a == b:
