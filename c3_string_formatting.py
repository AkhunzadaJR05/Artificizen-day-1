# String formatting - f-strings and .format()

name = "Sara"
marks = 87
percentage = 87.456

# f-strings (the one we'll mostly use)
print(f"Name: {name}, Marks: {marks}")
print(f"Percentage: {percentage:.2f}%")   # rounding to 2 decimals

# can put expressions inside f-strings too
print(f"Next year marks (if +5): {marks + 5}")

# .format() - older style, still shows up in some codebases
print("Name: {}, Marks: {}".format(name, marks))
print("Name: {0}, Marks: {1}, again {0}".format(name, marks))

# old % style, just so it's recognizable if seen elsewhere
print("Name: %s, Marks: %d" % (name, marks))

# multiline f-string example
report = f"""
Student Report
---------------
Name: {name}
Marks: {marks}
"""
print(report)
