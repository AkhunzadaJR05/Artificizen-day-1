"""
DAY 3 - TOPIC 4: map(), filter(), zip(), enumerate(), sorted() WITH A KEY
===========================================================================
Python's built-in functional style tools. These let you process lists
(and other iterables) without writing manual for-loops every time.

Setting for the examples below: Abdul Ahad manages student records for
Artificizen's Peshawar branch. He has lists of student names, marks, and
cities that need to be processed in different ways.
"""

students = ["Azlan", "Ahmed", "Usama"]
marks = [88, 95, 79]
cities = ["Peshawar", "Islamabad", "Peshawar"]


# -----------------------------------------------------------------
# 1. map() - APPLY A FUNCTION TO EVERY ITEM
# -----------------------------------------------------------------
# map(function, iterable) returns a map object, which is an iterator.
# You usually wrap it in list() to actually see the results.

def add_ten_percent_bonus(mark):
    return mark + (mark * 0.10)

bonus_marks = list(map(add_ten_percent_bonus, marks))
print("Marks with bonus:", bonus_marks)

# map() also works fine with a lambda for short logic
uppercase_names = list(map(lambda name: name.upper(), students))
print("Uppercase names:", uppercase_names)

# map() can take MORE THAN ONE iterable at once
totals = list(map(lambda name, mark: f"{name} scored {mark}", students, marks))
print(totals)


# -----------------------------------------------------------------
# 2. filter() - KEEP ONLY ITEMS THAT PASS A CONDITION
# -----------------------------------------------------------------
# filter(function, iterable) keeps items where the function returns True.

def passed(mark):
    return mark >= 80

passing_marks = list(filter(passed, marks))
print("Passing marks:", passing_marks)

# Same thing with a lambda
peshawar_students = list(filter(lambda city: city == "Peshawar", cities))
print("Students from Peshawar:", peshawar_students)


# -----------------------------------------------------------------
# 3. zip() - COMBINE MULTIPLE ITERABLES TOGETHER
# -----------------------------------------------------------------
# zip() pairs up items from each list at the same index, and stops
# at the shortest list if the lists are unequal in length.

combined = list(zip(students, marks, cities))
print("Combined records:", combined)

for name, mark, city in zip(students, marks, cities):
    print(f"{name} from {city} scored {mark}")

# unequal length example, zip stops at the shortest
short_list = [1, 2]
long_list = [1, 2, 3, 4, 5]
print(list(zip(short_list, long_list)))   # only 2 pairs


# -----------------------------------------------------------------
# 4. enumerate() - GET INDEX + VALUE TOGETHER WHILE LOOPING
# -----------------------------------------------------------------
# Instead of manually tracking a counter variable, enumerate() gives
# you the index automatically.

for index, name in enumerate(students):
    print(f"Student #{index + 1}: {name}")

# enumerate() also accepts a "start" value
for roll_number, name in enumerate(students, start=101):
    print(f"Roll No {roll_number}: {name}")


# -----------------------------------------------------------------
# 5. sorted() WITH A key FUNCTION
# -----------------------------------------------------------------
# sorted() returns a NEW sorted list, it does not modify the original.
# The key parameter tells Python exactly what value to sort by.

student_records = [
    {"name": "Azlan", "marks": 88},
    {"name": "Ahmed", "marks": 95},
    {"name": "Usama", "marks": 79},
]

# sort by marks ascending
by_marks_asc = sorted(student_records, key=lambda s: s["marks"])
print("Ascending by marks:", by_marks_asc)

# sort by marks descending
by_marks_desc = sorted(student_records, key=lambda s: s["marks"], reverse=True)
print("Descending by marks:", by_marks_desc)

# sort by name alphabetically
by_name = sorted(student_records, key=lambda s: s["name"])
print("Alphabetical by name:", by_name)


# -----------------------------------------------------------------
# 6. CHAINING THESE TOOLS TOGETHER (very common real pattern)
# -----------------------------------------------------------------
# Example: get names of students who passed, sorted by marks descending.

passing_students_sorted = sorted(
    filter(lambda s: s["marks"] >= 80, student_records),
    key=lambda s: s["marks"],
    reverse=True
)
print("Passing students, best first:", passing_students_sorted)


# ===================================================================
# EXTRA PRACTICE (combining ideas from the whole plan)
# ===================================================================

# Using map() and a lambda to square every number in a list
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda n: n ** 2, numbers))
print("Squared numbers:", squared)

# Using filter() to extract strings longer than 5 characters
words = ["Peshawar", "KP", "Artificizen", "Odoo", "Python"]
long_words = list(filter(lambda w: len(w) > 5, words))
print("Words longer than 5 characters:", long_words)


"""
SUMMARY NOTES:
- map(func, iterable) transforms every item, returns an iterator.
- filter(func, iterable) keeps only items where func returns True.
- zip(iter1, iter2, ...) pairs up items index by index, stops at the
  shortest iterable.
- enumerate(iterable, start=0) gives (index, value) pairs while
  looping, saves you from manually tracking a counter.
- sorted(iterable, key=..., reverse=...) returns a new sorted list,
  the key function tells Python what to sort by.
- All of these work great together with lambda for short, clean,
  one-line logic.
"""
