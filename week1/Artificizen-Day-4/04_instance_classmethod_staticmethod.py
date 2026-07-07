"""
DAY 4 - TOPIC 4: INSTANCE METHODS VS @classmethod VS @staticmethod
======================================================================

Python classes support three kinds of methods, and each one has a
different relationship with the class and its objects.

1. Instance method: the normal, everyday method. Takes self as the
   first parameter, and can access/change data on that specific
   object (self.something).

2. @classmethod: takes cls (the class itself) as the first parameter
   instead of self. It works with the CLASS as a whole, not one
   specific object. Commonly used for alternate constructors.

3. @staticmethod: takes neither self nor cls. It behaves like a
   regular function that just happens to live inside the class,
   because it is logically related to the class but does not need
   to touch the object or the class itself.
"""

# -----------------------------------------------------------------
# 1. INSTANCE METHOD (the normal case)
# -----------------------------------------------------------------

class Trainee:
    institute_name = "Artificizen"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show_result(self):   # instance method, uses self
        status = "Passed" if self.marks >= 50 else "Failed"
        print(f"{self.name} scored {self.marks}, status: {status}")

azlan = Trainee("Azlan", 88)
azlan.show_result()


# -----------------------------------------------------------------
# 2. @classmethod
# -----------------------------------------------------------------
# cls refers to the class itself (Trainee), not one specific object.
# A very common real use case is an "alternate constructor", a
# different way to build an object besides the normal __init__.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"{self.name} is {self.age} years old")

    @classmethod
    def from_birth_year(cls, name, birth_year):
        """
        Alternate constructor: build a Person using a birth year
        instead of directly providing the age.
        """
        current_year = 2026
        calculated_age = current_year - birth_year
        return cls(name, calculated_age)   # cls(...) is the same as Person(...)

# Normal way to create a Person
ahmed = Person("Ahmed", 24)
ahmed.introduce()

# Alternate way, using the classmethod instead
azlan_via_birth_year = Person.from_birth_year("Azlan", 2001)
azlan_via_birth_year.introduce()


# -----------------------------------------------------------------
# 3. @classmethod ALSO USED FOR CLASS-LEVEL DATA (see topic 3 file)
# -----------------------------------------------------------------

class Student:
    total_students = 0

    def __init__(self, name):
        self.name = name
        Student.total_students += 1

    @classmethod
    def show_total(cls):
        # cls.total_students works correctly even if a subclass of
        # Student is created later, because cls refers to whichever
        # class was actually used to call this method.
        print(f"Total students: {cls.total_students}")

Student("Azlan")
Student("Ahmed")
Student.show_total()


# -----------------------------------------------------------------
# 4. @staticmethod
# -----------------------------------------------------------------
# No self, no cls. Just a regular function placed inside the class
# because it is thematically related, usually a small helper or
# utility calculation.

class FeeCalculator:
    @staticmethod
    def apply_discount(price, discount_percent):
        return price - (price * discount_percent / 100)

    @staticmethod
    def is_valid_discount(discount_percent):
        return 0 <= discount_percent <= 100

# Called directly on the class, no object needed at all
print(FeeCalculator.apply_discount(15000, 10))
print(FeeCalculator.is_valid_discount(150))   # False, out of range
print(FeeCalculator.is_valid_discount(20))    # True


# -----------------------------------------------------------------
# 5. SIDE BY SIDE COMPARISON IN ONE CLASS
# -----------------------------------------------------------------

class Course:
    total_courses = 0

    def __init__(self, title, price):
        self.title = title
        self.price = price
        Course.total_courses += 1

    def show_price(self):   # instance method, needs self, needs actual data
        print(f"{self.title} costs {self.price}")

    @classmethod
    def show_total_courses(cls):   # classmethod, works with the class itself
        print(f"Total courses created: {cls.total_courses}")

    @staticmethod
    def is_expensive(price):   # staticmethod, standalone helper, no self/cls needed
        return price > 20000

python_course = Course("Python Revision", 15000)
odoo_course = Course("Odoo Development", 25000)

python_course.show_price()             # needs self, works on one object
Course.show_total_courses()            # needs cls, works on the class
print(Course.is_expensive(25000))      # needs neither, just a plain helper


"""
SUMMARY NOTES:
- Instance method: takes self, works with one specific object's data.
  Used the vast majority of the time.
- @classmethod: takes cls, works with the class itself. Very commonly
  used to build alternate constructors, like Person.from_birth_year().
- @staticmethod: takes neither self nor cls, it is a plain function
  that just lives inside the class for organizational purposes.
- Rule of thumb: if the method needs to read or change data on one
  object, use an instance method. If it needs to work with the class
  as a whole, use classmethod. If it does not need either, but still
  belongs conceptually with the class, use staticmethod.
"""
