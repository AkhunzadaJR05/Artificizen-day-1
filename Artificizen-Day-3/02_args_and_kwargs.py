"""
DAY 3 - TOPIC 2: *ARGS AND **KWARGS
====================================
Handling an unknown number of arguments in a function.

Sometimes you do not know in advance how many values will be passed to a
function. For example, Abdul Ahad at Artificizen might want a function
that can accept fees from any number of students at once, whether it is
one student or fifty. This is where *args and **kwargs come in.

*args  -> collects extra POSITIONAL arguments into a TUPLE
**kwargs -> collects extra KEYWORD arguments into a DICTIONARY

The names "args" and "kwargs" are just convention, the important part is
the * and ** symbols. You could technically name them *values or
**details, but sticking to args/kwargs makes code easier for other
developers to read.
"""

# -----------------------------------------------------------------
# 1. *ARGS - VARIABLE NUMBER OF POSITIONAL ARGUMENTS
# -----------------------------------------------------------------

def total_fee_collected(*args):
    """
    args behaves like a tuple here, so we can loop through it,
    use sum(), len(), indexing, everything a tuple supports.
    """
    print("Type of args:", type(args))
    return sum(args)

print(total_fee_collected(15000, 20000, 18000))       # 3 students
print(total_fee_collected(15000))                     # 1 student
print(total_fee_collected())                          # nobody paid yet, returns 0


# -----------------------------------------------------------------
# 2. **KWARGS - VARIABLE NUMBER OF KEYWORD ARGUMENTS
# -----------------------------------------------------------------

def student_profile(**kwargs):
    """
    kwargs behaves like a dictionary here, so we get key-value pairs.
    """
    print("Type of kwargs:", type(kwargs))
    for key, value in kwargs.items():
        print(f"{key}: {value}")

student_profile(name="Azlan", city="Peshawar", course="Python Revision")
print("-" * 40)
student_profile(name="Ahmed", city="Islamabad", course="FastAPI", batch=2026)


# -----------------------------------------------------------------
# 3. USING *ARGS AND **KWARGS TOGETHER
# -----------------------------------------------------------------
# Order matters: normal params, then *args, then **kwargs.

def enroll_student(name, *courses, **extra_info):
    print(f"Student: {name}")
    print(f"Courses enrolled: {courses}")
    print(f"Extra info: {extra_info}")

enroll_student(
    "Azlan",
    "Python", "OOP", "Odoo Basics",
    city="Peshawar",
    trainer="Abdul Ahad",
    batch="2026-A"
)


# -----------------------------------------------------------------
# 4. UNPACKING WITH * AND ** WHEN CALLING A FUNCTION
# -----------------------------------------------------------------
# The * and ** symbols also work the other way around, to unpack an
# existing list/dict INTO a function call.

def show_marks(subject1, subject2, subject3):
    print(f"Marks -> Subject1: {subject1}, Subject2: {subject2}, Subject3: {subject3}")

marks_list = [88, 92, 79]
show_marks(*marks_list)   # unpacks list into 3 separate positional arguments

student_info = {"subject1": 85, "subject2": 90, "subject3": 95}
show_marks(**student_info)  # unpacks dict into keyword arguments


# -----------------------------------------------------------------
# 5. WHY THIS MATTERS IN REAL CODE
# -----------------------------------------------------------------
# You will see *args and **kwargs a lot in frameworks like FastAPI and
# Odoo, especially in decorators and wrapper functions, because those
# functions do not know in advance what arguments the wrapped function
# will need. They just forward everything along.

def logger_wrapper(func):
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished function: {func.__name__}")
        return result
    return wrapper

@logger_wrapper
def calculate_discounted_fee(price, discount):
    return price - (price * discount / 100)

print(calculate_discounted_fee(15000, 10))


# ===================================================================
# PRACTICE QUESTION FROM THE PLAN:
# "Write a function that accepts any number of arguments and returns
# their sum (use *args)."
# ===================================================================

def sum_all(*args):
    """Returns the sum of any number of numeric arguments."""
    if not args:
        return 0
    return sum(args)

print("Sum of fees:", sum_all(15000, 20000, 18000, 12000))
print("Sum with no arguments:", sum_all())


"""
SUMMARY NOTES:
- *args collects extra positional arguments into a tuple.
- **kwargs collects extra keyword arguments into a dictionary.
- Order in function definition: normal params -> *args -> **kwargs.
- * and ** can also unpack an existing list or dict when CALLING
  a function, not just when defining one.
- Very commonly used in decorators and wrapper functions where the
  exact arguments are not known ahead of time.
"""
