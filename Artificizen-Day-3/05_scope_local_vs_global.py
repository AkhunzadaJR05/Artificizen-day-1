"""
DAY 3 - TOPIC 5: SCOPE - LOCAL VS GLOBAL, THE global KEYWORD
================================================================
Scope decides WHERE in your code a variable can be accessed from.

Think of it like rooms in Artificizen's Peshawar office. A variable
created inside a function is like something kept inside one private
room, Abdul Ahad in that room can use it, but people outside that room
cannot see it. A variable created outside any function, at the top
level of the script, is like something placed in the main hallway,
visible to everyone in the building.
"""

# -----------------------------------------------------------------
# 1. LOCAL SCOPE
# -----------------------------------------------------------------
# A variable created INSIDE a function only exists inside that function.
# Once the function finishes running, that variable is gone.

def calculate_bonus():
    bonus = 500   # local variable, only exists inside this function
    print("Bonus inside function:", bonus)

calculate_bonus()

# print(bonus)   # This would raise a NameError, bonus does not exist here


# -----------------------------------------------------------------
# 2. GLOBAL SCOPE
# -----------------------------------------------------------------
# A variable created at the top level of the script (outside any
# function) is global, meaning any function can READ it.

company_name = "Artificizen"   # global variable

def show_company():
    print("Reading global variable:", company_name)

show_company()


# -----------------------------------------------------------------
# 3. THE TRICKY PART: LOCAL VARIABLE SHADOWING A GLOBAL ONE
# -----------------------------------------------------------------
# If you try to ASSIGN a new value to a global variable's name inside
# a function without saying "global", Python assumes you are creating
# a brand new LOCAL variable instead, and this can confuse beginners.

student_count = 0   # global variable

def enroll_student_wrong():
    student_count = student_count + 1   # this will actually cause an ERROR
    print(student_count)

# enroll_student_wrong()
# Running the line above raises:
# UnboundLocalError: local variable 'student_count' referenced before assignment
# Python sees the assignment "student_count = ..." inside the function and
# immediately treats student_count as local for the WHOLE function, even
# on the line where you tried to read it first.


# -----------------------------------------------------------------
# 4. FIXING IT WITH THE global KEYWORD
# -----------------------------------------------------------------
# The "global" keyword tells Python: do not create a new local
# variable, use the one from the global scope instead.

student_count = 0   # global variable

def enroll_student_correct():
    global student_count
    student_count = student_count + 1
    print(f"Total students enrolled: {student_count}")

enroll_student_correct()   # Total students enrolled: 1
enroll_student_correct()   # Total students enrolled: 2
enroll_student_correct()   # Total students enrolled: 3

print("Final global count outside function:", student_count)


# -----------------------------------------------------------------
# 5. NESTED FUNCTIONS AND THE nonlocal KEYWORD (bonus, related idea)
# -----------------------------------------------------------------
# When you have a function inside another function, "nonlocal" lets
# the inner function modify a variable from the outer (enclosing)
# function, without making it fully global.

def batch_manager():
    batch_size = 10

    def add_student():
        nonlocal batch_size
        batch_size += 1
        print(f"Batch size is now {batch_size}")

    add_student()
    add_student()
    print(f"Final batch size: {batch_size}")

batch_manager()


# -----------------------------------------------------------------
# 6. BEST PRACTICE NOTE
# -----------------------------------------------------------------
# Overusing "global" is usually a sign of messy design. In real
# projects (like the FastAPI internship work or Odoo modules), it is
# much cleaner to pass values into functions as parameters and get
# results back with return, rather than relying on global state that
# any function can quietly change. global is good to understand, but
# should be used sparingly.

def enroll_student_clean(current_count):
    """Cleaner approach, no global keyword needed at all."""
    return current_count + 1

count = 0
count = enroll_student_clean(count)
count = enroll_student_clean(count)
print("Count using the clean approach:", count)


"""
SUMMARY NOTES:
- Local variables live inside a function and disappear once it ends.
- Global variables live at the top level of a script and can be READ
  by any function without special keywords.
- To ASSIGN a new value to a global variable from inside a function,
  you must first declare it with the "global" keyword.
- nonlocal is the equivalent tool for nested functions, letting an
  inner function modify a variable from its enclosing function.
- In real projects, prefer passing values as parameters and returning
  results, rather than depending heavily on global variables.
"""
