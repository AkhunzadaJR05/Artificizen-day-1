"""
DAY 3 - TOPIC 1: FUNCTION BASICS
=================================
def, parameters, return values, default arguments

Written while revising for Odoo training prep.
Think of a function as a small reusable machine. You give it some input
(parameters), it does its job, and it hands you back a result (return value).
Instead of writing the same block of code again and again, you wrap it in a
function and just call it whenever needed.

Real life example: imagine Abdul Ahad runs a small training center in
Peshawar called Artificizen. Every time a new student like Azlan or Ahmed
joins, Abdul Ahad has to calculate their course fee after discount. Instead
of doing that calculation by hand every single time, he writes one function
and reuses it for every student.
"""

# -----------------------------------------------------------------
# 1. BASIC FUNCTION DEFINITION
# -----------------------------------------------------------------
# "def" is the keyword used to define a function.
# The name should describe what the function does.

def greet_student(name):
    """A very simple function that takes one parameter and prints a message."""
    print(f"Welcome to Artificizen, {name}!")

greet_student("Azlan")
greet_student("Ahmed")


# -----------------------------------------------------------------
# 2. PARAMETERS VS ARGUMENTS
# -----------------------------------------------------------------
# Parameter = the variable name written inside the function definition.
# Argument  = the actual value passed when calling the function.

def add_numbers(a, b):      # a and b are PARAMETERS
    return a + b

result = add_numbers(5, 10)  # 5 and 10 are ARGUMENTS
print("Sum:", result)


# -----------------------------------------------------------------
# 3. RETURN VALUES
# -----------------------------------------------------------------
# A function does not have to print anything. It can "return" a value
# back to whoever called it, so that value can be stored or reused.
# If there is no return statement, Python automatically returns None.

def calculate_fee(course_price, discount_percent):
    """Calculates the final fee after applying a discount."""
    discount_amount = course_price * (discount_percent / 100)
    final_fee = course_price - discount_amount
    return final_fee

azlan_fee = calculate_fee(15000, 10)
ahmed_fee = calculate_fee(15000, 20)

print(f"Azlan's fee after discount: {azlan_fee}")
print(f"Ahmed's fee after discount: {ahmed_fee}")


# A function with NO return statement returns None by default.
def log_message(msg):
    print(f"[LOG]: {msg}")

output = log_message("Student record saved")
print("What log_message returned:", output)  # None


# -----------------------------------------------------------------
# 4. DEFAULT ARGUMENTS
# -----------------------------------------------------------------
# You can give a parameter a default value. If the caller does not
# provide that argument, Python will use the default instead.
# Default arguments must always come AFTER non-default ones.

def register_student(name, city="Peshawar", course="Python Basics"):
    print(f"{name} from {city} registered for {course}")

register_student("Azlan")                              # uses both defaults
register_student("Ahmed", "Islamabad")                  # overrides city only
register_student("Usama", "Peshawar", "Odoo Development")  # overrides both


# -----------------------------------------------------------------
# 5. KEYWORD ARGUMENTS
# -----------------------------------------------------------------
# You can pass arguments by name instead of by position. This makes the
# call more readable, especially when a function has many parameters.

register_student(name="Ahmed", course="FastAPI Internship")


# -----------------------------------------------------------------
# 6. MULTIPLE RETURN VALUES
# -----------------------------------------------------------------
# Python allows returning more than one value at once. Internally this
# is just returning a tuple, which then gets unpacked.

def get_student_stats(marks_list):
    highest = max(marks_list)
    lowest = min(marks_list)
    average = sum(marks_list) / len(marks_list)
    return highest, lowest, average

top, low, avg = get_student_stats([80, 92, 76, 88])
print(f"Highest: {top}, Lowest: {low}, Average: {avg:.2f}")


# ===================================================================
# PRACTICE QUESTION FROM THE PLAN:
# "Write a function with a default argument, and add a comment
# explaining why mutable default arguments (like a list) are risky."
# ===================================================================

# WRONG WAY (dangerous). Never use a mutable object like a list or dict
# as a default argument value.
def add_course_wrong(course, course_list=[]):
    # PROBLEM: Python creates the default list ONCE, when the function is
    # defined, not every time it is called. That same list object gets
    # reused across every call that does not pass its own list, so data
    # from one call leaks into the next call. This is a classic Python
    # trap that even experienced developers fall into.
    course_list.append(course)
    return course_list

print(add_course_wrong("Python"))   # ['Python']
print(add_course_wrong("OOP"))      # ['Python', 'OOP']  <-- unexpected!


# CORRECT WAY. Use None as the default, then create a new list inside
# the function body if nothing was passed.
def add_course_correct(course, course_list=None):
    if course_list is None:
        course_list = []
    course_list.append(course)
    return course_list

print(add_course_correct("Python"))   # ['Python']
print(add_course_correct("OOP"))      # ['OOP']  <-- correct, fresh list each time


"""
SUMMARY NOTES:
- def keyword defines a function, followed by its name and parentheses.
- Parameters are placeholders, arguments are the real values passed in.
- return sends a value back; without it, the function returns None.
- Default arguments must come after required ones in the definition.
- Never use a mutable type (list, dict, set) as a default argument.
  Use None and create the object fresh inside the function instead.
"""
