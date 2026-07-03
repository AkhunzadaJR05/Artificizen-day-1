"""
DAY 4 - TOPIC 1: CLASSES AND OBJECTS
======================================
Defining a class, creating instances.

A class is like a blueprint, and an object (also called an instance)
is something built from that blueprint. The class itself does not
hold any real data, it just describes what every object made from it
will look like and what it can do.

Real life example: think of "Student" as a blueprint. Abdul Ahad at
Artificizen in Peshawar does not have one single student, he has many
students like Azlan, Ahmed, and Usama, each one built from the same
Student blueprint but holding their own separate data.
"""

# -----------------------------------------------------------------
# 1. DEFINING A CLASS
# -----------------------------------------------------------------
# class keyword, followed by the class name. Convention: class names
# use PascalCase (capital letter at the start of each word).

class Student:
    pass   # an empty class for now, just to show the basic syntax

# Creating an object (instance) from the class
azlan = Student()
print("Type of azlan:", type(azlan))
print("Is azlan an instance of Student?", isinstance(azlan, Student))


# -----------------------------------------------------------------
# 2. A CLASS WITH ATTRIBUTES AND METHODS
# -----------------------------------------------------------------
# Attributes = data stored on an object (like name, city, course)
# Methods = functions defined inside a class, describing behavior

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

# Creating two separate Car objects, each with its own data
car1 = Car("Fiat", "500", 2019)
car2 = Car("Toyota", "Corolla", 2022)

car1.display_info()
car2.display_info()

# Each object keeps its own independent copy of the attributes
print("car1 brand:", car1.brand)
print("car2 brand:", car2.brand)


# -----------------------------------------------------------------
# 3. MULTIPLE OBJECTS FROM THE SAME CLASS
# -----------------------------------------------------------------
# This is the whole point of classes, write the blueprint once, then
# create as many objects as needed from it.

class Trainee:
    def __init__(self, name, city, course):
        self.name = name
        self.city = city
        self.course = course

    def introduce(self):
        print(f"Hi, I am {self.name} from {self.city}, studying {self.course}.")

azlan = Trainee("Azlan", "Peshawar", "Python Basics")
ahmed = Trainee("Ahmed", "Islamabad", "FastAPI")
usama = Trainee("Usama", "Peshawar", "Odoo Development")

for trainee in (azlan, ahmed, usama):
    trainee.introduce()


# -----------------------------------------------------------------
# 4. ACCESSING AND CHANGING ATTRIBUTES AFTER CREATION
# -----------------------------------------------------------------
# Attributes can be read and updated directly using dot notation,
# unless the class is designed to restrict this (covered later in
# the encapsulation and property topics).

print("Before update:", usama.course)
usama.course = "Odoo Server Framework 101"
print("After update:", usama.course)


# -----------------------------------------------------------------
# 5. OBJECTS ARE INDEPENDENT OF EACH OTHER
# -----------------------------------------------------------------
# Changing one object's attribute does NOT affect any other object,
# because each object stores its own separate copy of the data.

azlan.course = "Advanced Python"
print("azlan course:", azlan.course)
print("ahmed course (unaffected):", ahmed.course)


"""
SUMMARY NOTES:
- A class is a blueprint, an object is a real thing built from it.
- Use the class keyword and PascalCase naming for class names.
- Each object created from a class has its own independent copy of
  the attributes defined for it.
- Methods are just functions defined inside a class, describing what
  objects of that class can do.
- You can have as many objects from one class as you need, this is
  the whole reason classes exist, to avoid repeating structure.
"""
