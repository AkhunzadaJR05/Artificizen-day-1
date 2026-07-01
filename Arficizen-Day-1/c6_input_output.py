# input() / print() with sep and end

name = input("What's your name? ")
age = input("What's your age? ")

print("Hello", name, "you are", age, "years old")

# print with sep
print("apple", "banana", "cherry", sep=", ")

# print with end (default end is newline)
print("Loading", end="")
print("...", end="")
print("done")

# combining sep and end
print("a", "b", "c", sep="-", end="!\n")

# note: input() always returns a string, need to cast for numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum:", num1 + num2)
