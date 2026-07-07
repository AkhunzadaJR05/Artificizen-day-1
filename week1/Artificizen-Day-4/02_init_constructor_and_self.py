"""
DAY 4 - TOPIC 2: THE __init__ CONSTRUCTOR AND self
=====================================================

__init__ is a special method that Python automatically runs whenever
a new object is created from a class. It is called a "constructor"
because it is where the object gets constructed and set up with its
initial data. You do not call __init__ yourself, Python calls it for
you the moment you write ClassName(...).

self refers to the specific object being worked on. Every method
inside a class automatically receives the object itself as the first
argument, and by convention we name that first argument "self".
Python passes it in automatically, you never type it yourself when
calling the method.
"""

# -----------------------------------------------------------------
# 1. BASIC __init__ EXAMPLE
# -----------------------------------------------------------------

class Trainee:
    def __init__(self, name, city):
        # self.name means "store this value ON this specific object"
        self.name = name
        self.city = city
        print(f"A new Trainee object was just created for {name}")

azlan = Trainee("Azlan", "Peshawar")   # __init__ runs automatically here
ahmed = Trainee("Ahmed", "Islamabad")  # __init__ runs again, separately

print(azlan.name, azlan.city)
print(ahmed.name, ahmed.city)


# -----------------------------------------------------------------
# 2. WHAT self ACTUALLY MEANS (proving it step by step)
# -----------------------------------------------------------------
# When you write azlan.introduce(), Python is really doing
# Trainee.introduce(azlan) behind the scenes. self IS azlan in that
# call. This is why self.name inside the method correctly refers to
# azlan's own name, not ahmed's.

class TraineeDemo:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"self is currently pointing at the object for: {self.name}")

demo1 = TraineeDemo("Azlan")
demo2 = TraineeDemo("Ahmed")

demo1.introduce()   # self = demo1 inside this call
demo2.introduce()   # self = demo2 inside this call


# -----------------------------------------------------------------
# 3. __init__ WITH DEFAULT VALUES
# -----------------------------------------------------------------
# Just like regular functions, __init__ parameters can have defaults.

class Course:
    def __init__(self, title, trainer="Abdul Ahad", duration_weeks=2):
        self.title = title
        self.trainer = trainer
        self.duration_weeks = duration_weeks

    def show_details(self):
        print(f"{self.title} taught by {self.trainer}, {self.duration_weeks} weeks long")

course1 = Course("Python Revision")                       # uses both defaults
course2 = Course("FastAPI Internship", "Ahmed", 4)         # overrides both

course1.show_details()
course2.show_details()


# -----------------------------------------------------------------
# 4. WHAT HAPPENS WITHOUT __init__
# -----------------------------------------------------------------
# If you skip __init__, the object is created with no data at all,
# and you would have to set attributes manually one by one after
# creation, which is messy and easy to get wrong.

class BareTrainee:
    pass

bare = BareTrainee()
bare.name = "Usama"    # attribute set manually, outside the class
print("Manually set attribute:", bare.name)
# This works, but there is no guarantee every BareTrainee object
# actually gets a name set, which is exactly the problem __init__
# solves properly.


# -----------------------------------------------------------------
# 5. DOING VALIDATION OR CALCULATIONS INSIDE __init__
# -----------------------------------------------------------------
# __init__ is not limited to just storing values directly, it can
# also do calculations or basic checks before storing anything.

class BankAccount:
    def __init__(self, owner_name, opening_balance):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.owner_name = owner_name
        self.balance = opening_balance
        self.account_opened_with = opening_balance   # keeping a record

account = BankAccount("Azlan", 5000)
print(f"{account.owner_name}'s account opened with {account.account_opened_with}")

# This would raise a ValueError, opening balance cannot be negative:
# broken_account = BankAccount("Ahmed", -100)


"""
SUMMARY NOTES:
- __init__ runs automatically the moment an object is created, it
  sets up the object's starting data.
- self refers to the specific object a method is currently running
  on, Python passes it automatically, you never pass it yourself.
- __init__ can have default parameter values, just like any function.
- __init__ can also validate input or run calculations before storing
  the final values on the object.
- Skipping __init__ means attributes have to be set manually after
  creation, which is unreliable and not recommended.
"""
