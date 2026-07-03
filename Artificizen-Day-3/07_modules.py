"""
DAY 3 - TOPIC 7: MODULES
==========================
import, from ... import, writing your own module

A module is simply a .py file containing Python code (functions,
classes, variables) that you can reuse in other files. Python's
standard library itself is made of modules, like math, os, json,
random, and datetime. You can also write your own module and import
it, which is exactly what happens in real projects like the FastAPI
internship work and the n8n automation scripts, where logic gets
split across multiple files for organization.

NOTE: This file demonstrates module usage using Python's built-in
modules, and also shows (in comments) how you would structure your
own custom module across two separate files, since a module import
only makes sense when there are actually two files involved.
"""

# -----------------------------------------------------------------
# 1. IMPORTING AN ENTIRE MODULE
# -----------------------------------------------------------------
# When you import the whole module, you must prefix everything you
# use from it with the module name.

import math

print("Square root of 81:", math.sqrt(81))
print("Value of pi:", math.pi)
print("Ceiling of 4.2:", math.ceil(4.2))
print("Floor of 4.8:", math.floor(4.8))


# -----------------------------------------------------------------
# 2. from ... import ... (importing specific parts)
# -----------------------------------------------------------------
# This lets you use the name directly, without the module prefix.
# Useful when you only need one or two things from a large module.

from math import sqrt, pi

print("Square root using direct import:", sqrt(64))
print("Pi using direct import:", pi)


# -----------------------------------------------------------------
# 3. IMPORTING WITH AN ALIAS
# -----------------------------------------------------------------
# Common in real projects to shorten long module names.

import math as m
print("Square root with alias:", m.sqrt(100))

# This exact pattern is everywhere in data work, for example:
# import pandas as pd
# import numpy as np


# -----------------------------------------------------------------
# 4. from module import *  (generally discouraged)
# -----------------------------------------------------------------
# This imports EVERYTHING from a module directly into your namespace.
# It is convenient but risky, because it can silently overwrite
# variable or function names you already have, and it makes it
# unclear where a given name actually came from when reading code.

# from math import *
# print(sqrt(49))   # works, but unclear at a glance where sqrt came from


# -----------------------------------------------------------------
# 5. OTHER COMMONLY USED STANDARD LIBRARY MODULES
# -----------------------------------------------------------------

import random
import datetime

# random module: useful for things like randomizing send delays in
# Ryanson Logistics style automation scripts
random_delay = random.randint(5, 20)
print(f"Random delay in seconds: {random_delay}")

# datetime module: useful for timestamps in logs
now = datetime.datetime.now()
print("Current timestamp:", now)


# -----------------------------------------------------------------
# 6. WRITING YOUR OWN MODULE (explained, since it needs 2 files)
# -----------------------------------------------------------------
# In a real folder, you would create a separate file, for example:
#
#   student_utils.py
#   ------------------------------------------------
#   def calculate_fee(price, discount):
#       return price - (price * discount / 100)
#
#   def welcome_message(name):
#       return f"Welcome to Artificizen, {name}!"
#
#   PESHAWAR_BRANCH_CODE = "PSH-01"
#   ------------------------------------------------
#
# Then, in another file sitting in the SAME folder, for example
# main.py, you would import it like this:
#
#   import student_utils
#   print(student_utils.calculate_fee(15000, 10))
#   print(student_utils.welcome_message("Azlan"))
#
#   OR
#
#   from student_utils import calculate_fee, welcome_message
#   print(calculate_fee(15000, 10))
#   print(welcome_message("Ahmed"))
#
# Python finds student_utils.py automatically because it is in the
# same directory as main.py. For modules in different folders, you
# would need to work with packages (folders containing an
# __init__.py file) or adjust the Python path.


# -----------------------------------------------------------------
# 7. THE if __name__ == "__main__": PATTERN
# -----------------------------------------------------------------
# Every Python file has a built-in variable called __name__.
# When you RUN a file directly, __name__ equals "__main__".
# When that same file is IMPORTED by another file, __name__ equals
# the module's actual name instead.
# This lets you write test code inside a module that only runs when
# the file is executed directly, not when it gets imported elsewhere.

def calculate_total_batch_fee(fees):
    return sum(fees)

if __name__ == "__main__":
    # This block only runs when this file itself is executed,
    # for example: python 07_modules.py
    # It will NOT run if some other file does "import 07_modules"
    test_fees = [15000, 20000, 18000]
    print("Test run, total batch fee:", calculate_total_batch_fee(test_fees))


"""
SUMMARY NOTES:
- import module_name brings in the whole module, use module_name.thing
  to access its contents.
- from module_name import thing brings in specific parts directly,
  no prefix needed.
- import module_name as alias shortens long module names.
- from module import * is generally avoided in real projects because
  it makes code harder to trace and can cause naming conflicts.
- Writing your own module is just writing a normal .py file with
  functions, classes, or variables, then importing it from another
  file in the same folder.
- if __name__ == "__main__": lets a file behave differently depending
  on whether it was run directly or imported by something else.
"""
