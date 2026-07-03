"""
DAY 4 - TOPIC 6: @property FOR CONTROLLED ATTRIBUTE ACCESS
==============================================================
Getters and setters, the Pythonic way.

In some other languages, developers write separate getName() and
setName() methods to control access to private data. Python offers a
cleaner alternative called @property, which lets you keep the simple
dot notation (object.name) on the outside, while secretly running
your own logic (validation, calculation, formatting) behind the
scenes whenever that attribute is read or changed.
"""

# -----------------------------------------------------------------
# 1. THE PROBLEM WITHOUT @property
# -----------------------------------------------------------------
# If __balance is private, we would normally need separate getter
# and setter METHODS to interact with it, which means calling them
# with parentheses every time, like get_balance() and set_balance(x).
# This is not wrong, but it is not the cleanest style in Python.

class BankAccountManual:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

account = BankAccountManual(5000)
print(account.get_balance())
account.set_balance(8000)
print(account.get_balance())


# -----------------------------------------------------------------
# 2. THE SAME IDEA USING @property (the Pythonic way)
# -----------------------------------------------------------------
# @property turns a method into something that LOOKS like a normal
# attribute when accessed, no parentheses needed at all.

class BankAccount:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self.__balance = balance

    @property
    def balance(self):
        """This is the GETTER. Runs when someone reads account.balance"""
        return self.__balance

    @balance.setter
    def balance(self, amount):
        """This is the SETTER. Runs when someone writes account.balance = x"""
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = amount

azlan_account = BankAccount("Azlan", 5000)

print(azlan_account.balance)     # looks like plain attribute access, but the getter ran
azlan_account.balance = 8000     # looks like plain assignment, but the setter ran
print(azlan_account.balance)

# The validation still applies, even though the syntax looks simple:
try:
    azlan_account.balance = -500
except ValueError as e:
    print("Blocked by the setter:", e)


# -----------------------------------------------------------------
# 3. A PRIVATE ATTRIBUTE EXPOSED SAFELY THROUGH @property
# -----------------------------------------------------------------
# This matches the practice question directly: expose a private
# attribute safely, allowing controlled reading and writing.

class Trainee:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks   # private, not directly reachable from outside

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if not (0 <= value <= 100):
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = value

ahmed = Trainee("Ahmed", 95)
print(ahmed.marks)

ahmed.marks = 88   # goes through the setter, passes validation
print(ahmed.marks)

try:
    ahmed.marks = 150   # invalid, should be blocked by the setter
except ValueError as e:
    print("Rejected:", e)


# -----------------------------------------------------------------
# 4. READ-ONLY PROPERTIES (getter only, no setter)
# -----------------------------------------------------------------
# If you only define the getter and skip the setter, that attribute
# becomes effectively read-only from outside the class, any attempt
# to assign a new value will raise an AttributeError.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        """Calculated on the fly, not stored directly, and read-only."""
        return 3.14159 * (self.radius ** 2)

circle = Circle(5)
print("Circle area:", circle.area)

# This would raise an AttributeError, since no setter was defined:
# circle.area = 100


# -----------------------------------------------------------------
# 5. FULL EXAMPLE COMBINING EVERYTHING FROM TODAY
# -----------------------------------------------------------------

class Person:
    def __init__(self, name, birth_year):
        self.name = name
        self.__birth_year = birth_year

    @property
    def age(self):
        current_year = 2026
        return current_year - self.__birth_year

    @classmethod
    def from_age(cls, name, age):
        current_year = 2026
        birth_year = current_year - age
        return cls(name, birth_year)

usama = Person("Usama", 2001)
print(f"{usama.name} is {usama.age} years old")   # age calculated live via property

azlan_person = Person.from_age("Azlan", 23)
print(f"{azlan_person.name} is {azlan_person.age} years old")


"""
SUMMARY NOTES:
- @property turns a method into something that behaves like a plain
  attribute when READ, no parentheses needed.
- @propertyname.setter defines what happens when that same name is
  ASSIGNED a new value, and can include validation.
- Defining only a getter (no setter) makes that attribute effectively
  read-only from outside the class.
- This is the Pythonic replacement for old-style getName()/setName()
  methods seen in other languages, it keeps clean syntax on the
  outside while still fully controlling access on the inside.
"""
