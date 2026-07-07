"""
DAY 3 - TOPIC 3: LAMBDA FUNCTIONS
==================================
Small, anonymous, one-line functions.

A lambda function is basically a mini function that you do not bother
naming with "def" because you only need it briefly, usually as an
argument to another function like sorted(), map(), or filter().

Syntax:
    lambda parameters: expression

The expression is automatically returned, you do not write "return".
A lambda can only contain a single expression, no loops, no multiple
statements, no print() blocks of logic.
"""

# -----------------------------------------------------------------
# 1. BASIC LAMBDA VS NORMAL FUNCTION
# -----------------------------------------------------------------

# Normal function
def square(x):
    return x * x

# Same logic as a lambda
square_lambda = lambda x: x * x

print(square(5))
print(square_lambda(5))


# -----------------------------------------------------------------
# 2. LAMBDA WITH MULTIPLE ARGUMENTS
# -----------------------------------------------------------------

add = lambda a, b: a + b
print(add(10, 20))

calculate_fee_lambda = lambda price, discount: price - (price * discount / 100)
print(calculate_fee_lambda(15000, 10))


# -----------------------------------------------------------------
# 3. LAMBDA WITH DEFAULT ARGUMENTS
# -----------------------------------------------------------------

greet = lambda name, city="Peshawar": f"{name} is from {city}"
print(greet("Azlan"))
print(greet("Ahmed", "Lahore"))


# -----------------------------------------------------------------
# 4. WHY USE LAMBDA AT ALL? (the real use case)
# -----------------------------------------------------------------
# Lambdas shine when you need a quick throwaway function as an
# argument to something else, and writing a full def function for it
# would feel unnecessary.

students = [
    {"name": "Azlan", "marks": 88},
    {"name": "Ahmed", "marks": 95},
    {"name": "Usama", "marks": 79},
]

# Sort students by marks, highest first, using a lambda as the key
sorted_students = sorted(students, key=lambda student: student["marks"], reverse=True)

for s in sorted_students:
    print(f"{s['name']}: {s['marks']}")


# -----------------------------------------------------------------
# 5. LAMBDA INSIDE map() AND filter()
# -----------------------------------------------------------------

fees = [15000, 20000, 18000, 12000]

# Apply a 10 percent discount to every fee using map + lambda
discounted_fees = list(map(lambda fee: fee - (fee * 0.10), fees))
print("Discounted fees:", discounted_fees)

# Keep only fees above 15000 using filter + lambda
high_fees = list(filter(lambda fee: fee > 15000, fees))
print("High fees:", high_fees)


# -----------------------------------------------------------------
# 6. WHEN NOT TO USE LAMBDA
# -----------------------------------------------------------------
# If the logic needs more than one line, or needs a proper name for
# readability, use a normal def function instead. Trying to cram
# complex logic into a lambda just makes code hard to read.

# BAD practice (too much crammed into a lambda, avoid this style):
# messy = lambda x: x**2 if x % 2 == 0 else x**3 if x % 3 == 0 else x

# GOOD practice, same logic but readable:
def classify_number(x):
    if x % 2 == 0:
        return x ** 2
    elif x % 3 == 0:
        return x ** 3
    else:
        return x

print(classify_number(6))


"""
SUMMARY NOTES:
- lambda arguments: expression, no "return" keyword needed.
- Best used for short, throwaway logic passed into sorted(), map(),
  filter(), or similar functions.
- Cannot contain multiple statements or loops, only a single
  expression.
- If the logic is complex or reused often, write a normal named
  function instead, it will be far more readable for anyone reviewing
  the code later, including future you.
"""
