"""
DAY 3 - PRACTICE QUESTIONS, SOLVED
=====================================
All 6 practice questions from the Day 3 plan, answered in one file so
they can be run and tested together. Each solution reuses concepts
from the topic files (01 to 07) in this same folder.
"""

# ===================================================================
# Q1. Write a function that accepts any number of arguments and
#     returns their sum (use *args).
# ===================================================================

def sum_all_arguments(*args):
    """Accepts any number of numeric arguments and returns their sum."""
    return sum(args)

print("Q1 Result:", sum_all_arguments(15000, 20000, 18000))
print("Q1 Result (no arguments):", sum_all_arguments())
print("-" * 50)


# ===================================================================
# Q2. Use map() and a lambda to square every number in a list.
# ===================================================================

numbers = [1, 2, 3, 4, 5, 6]
squared_numbers = list(map(lambda x: x ** 2, numbers))

print("Q2 Original numbers:", numbers)
print("Q2 Squared numbers:", squared_numbers)
print("-" * 50)


# ===================================================================
# Q3. Use filter() to extract all strings longer than 5 characters
#     from a list.
# ===================================================================

city_words = ["Peshawar", "KP", "Artificizen", "Odoo", "Islamabad", "Azlan"]
long_words = list(filter(lambda word: len(word) > 5, city_words))

print("Q3 Original list:", city_words)
print("Q3 Words longer than 5 characters:", long_words)
print("-" * 50)


# ===================================================================
# Q4. Write a recursive function to calculate the factorial of a
#     number.
# ===================================================================

def factorial(n):
    """Recursively calculates n! (n factorial)."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Q4 Factorial of 5:", factorial(5))
print("Q4 Factorial of 7:", factorial(7))
print("-" * 50)


# ===================================================================
# Q5. Sort a list of dictionaries (e.g., students with name and marks)
#     by marks using sorted() and a key function.
# ===================================================================

students = [
    {"name": "Azlan", "marks": 88},
    {"name": "Ahmed", "marks": 95},
    {"name": "Usama", "marks": 79},
    {"name": "Abdul Ahad", "marks": 99},
]

sorted_by_marks_desc = sorted(students, key=lambda student: student["marks"], reverse=True)

print("Q5 Students sorted by marks, highest first:")
for rank, student in enumerate(sorted_by_marks_desc, start=1):
    print(f"  {rank}. {student['name']} - {student['marks']} marks")
print("-" * 50)


# ===================================================================
# Q6. Write a function with a default argument, and add a comment
#     explaining why mutable default arguments (like a list) are
#     risky in Python.
# ===================================================================

# RISKY version, shown here only to explain the problem, not to use.
def add_batch_wrong(student_name, batch_list=[]):
    # DANGER: this default list is created only ONCE, the very first
    # time Python reads this function definition. Every future call
    # that does not pass its own batch_list will keep reusing and
    # modifying that SAME list object, so old data leaks into new
    # calls in a way that is very confusing to debug.
    batch_list.append(student_name)
    return batch_list

print("Q6 Risky version, call 1:", add_batch_wrong("Azlan"))
print("Q6 Risky version, call 2:", add_batch_wrong("Ahmed"))
# Notice call 2 still contains Azlan, even though we never passed it in

# SAFE version, this is the correct way to write it.
def add_batch_correct(student_name, batch_list=None):
    if batch_list is None:
        batch_list = []   # a brand new list is created fresh on every call
    batch_list.append(student_name)
    return batch_list

print("Q6 Safe version, call 1:", add_batch_correct("Azlan"))
print("Q6 Safe version, call 2:", add_batch_correct("Ahmed"))
# Each call now correctly starts with an empty list
print("-" * 50)


"""
END OF DAY 3 PRACTICE QUESTIONS

Quick recap of what each question reinforced:
Q1 -> *args for flexible positional arguments
Q2 -> map() combined with lambda for transforming a list
Q3 -> filter() combined with lambda for conditional selection
Q4 -> recursion with a proper base case
Q5 -> sorted() with a custom key function on a list of dictionaries
Q6 -> the mutable default argument trap, and how to avoid it properly
"""
