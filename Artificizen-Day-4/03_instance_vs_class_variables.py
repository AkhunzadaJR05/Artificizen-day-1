"""
DAY 4 - TOPIC 3: INSTANCE VARIABLES VS CLASS VARIABLES
==========================================================

Instance variable: belongs to ONE specific object. Defined using
self.variable_name, usually inside __init__. Every object gets its
own separate copy.

Class variable: belongs to the CLASS ITSELF, shared by every object
made from that class. Defined directly inside the class body, but
outside any method. There is only ever ONE copy, shared everywhere.

Real life example: at Artificizen, each trainee (Azlan, Ahmed, Usama)
has their own individual marks, that is an instance variable. But the
name of the training center, "Artificizen", is the same for every
single trainee, that is a class variable.
"""

# -----------------------------------------------------------------
# 1. BASIC EXAMPLE, BOTH TYPES TOGETHER
# -----------------------------------------------------------------

class Trainee:
    institute_name = "Artificizen"   # class variable, shared by ALL objects

    def __init__(self, name, marks):
        self.name = name       # instance variable, unique per object
        self.marks = marks     # instance variable, unique per object

azlan = Trainee("Azlan", 88)
ahmed = Trainee("Ahmed", 95)

print(azlan.name, azlan.marks, azlan.institute_name)
print(ahmed.name, ahmed.marks, ahmed.institute_name)

# Both objects share the exact same institute_name, from the class itself
print("Same institute for both?", azlan.institute_name == ahmed.institute_name)


# -----------------------------------------------------------------
# 2. CHANGING A CLASS VARIABLE THROUGH THE CLASS AFFECTS EVERYONE
# -----------------------------------------------------------------

Trainee.institute_name = "Artificizen Peshawar Branch"
print(azlan.institute_name)   # updated automatically
print(ahmed.institute_name)   # updated automatically, same shared value


# -----------------------------------------------------------------
# 3. THE TRAP: SETTING THE SAME NAME ON AN INSTANCE CREATES A NEW
#    INSTANCE VARIABLE, IT DOES NOT CHANGE THE CLASS VARIABLE
# -----------------------------------------------------------------

azlan.institute_name = "Azlan's Personal Copy"
# This line does NOT change the class variable, it creates a brand
# new INSTANCE variable on azlan only, which now shadows (hides) the
# class variable just for this one object.

print("azlan now has his own copy:", azlan.institute_name)
print("ahmed still uses the shared class variable:", ahmed.institute_name)
print("The class variable itself is untouched:", Trainee.institute_name)


# -----------------------------------------------------------------
# 4. PRACTICAL USE CASE: TRACKING HOW MANY OBJECTS WERE CREATED
# -----------------------------------------------------------------
# This is a very common real use for class variables, counting
# instances across the whole class.

class Student:
    total_students = 0   # class variable, one shared counter

    def __init__(self, name):
        self.name = name           # instance variable, unique per object
        Student.total_students += 1   # increases the SHARED counter

    @classmethod
    def show_total(cls):
        print(f"Total students created so far: {cls.total_students}")

s1 = Student("Azlan")
Student.show_total()   # 1

s2 = Student("Ahmed")
Student.show_total()   # 2

s3 = Student("Usama")
Student.show_total()   # 3

print("Accessing directly through the class:", Student.total_students)
print("Accessing through any instance also works:", s1.total_students)


# -----------------------------------------------------------------
# 5. WHY Student.total_students += 1 AND NOT self.total_students += 1
# -----------------------------------------------------------------
# self.total_students += 1 would actually be read as:
#   self.total_students = self.total_students + 1
# The right side reads the shared class variable correctly, but the
# left side then creates a brand new INSTANCE variable on that one
# object, exactly like the trap shown in section 3. Using the class
# name directly (Student.total_students) avoids that mistake and
# makes it clear you intend to update the shared value.


"""
SUMMARY NOTES:
- Instance variables live inside __init__ using self., unique to
  each object.
- Class variables live directly inside the class body, shared by
  every object made from that class.
- Changing a class variable through the CLASS updates it everywhere.
- Changing it through a specific INSTANCE creates a separate copy on
  that object only, it does not touch the shared class variable.
- Class variables are commonly used for things like counting how
  many objects have been created, or storing a value that truly
  should be identical across every instance.
"""
