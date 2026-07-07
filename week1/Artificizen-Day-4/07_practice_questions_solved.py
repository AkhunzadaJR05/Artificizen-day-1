"""
DAY 4 - PRACTICE QUESTIONS, SOLVED
=====================================
All 5 practice questions from the Day 4 plan, answered in one file so
they can be run and tested together. Each solution reuses concepts
from the topic files (01 to 06) in this same folder.
"""

# ===================================================================
# Q1. Create a Car class with attributes (brand, model, year) and a
#     method that displays the car's info.
# ===================================================================

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

print("Q1:")
car1 = Car("Fiat", "500", 2019)
car1.display_info()
print("-" * 50)


# ===================================================================
# Q2. Create a BankAccount class with deposit() and withdraw()
#     methods; prevent withdrawals beyond the balance.
# ===================================================================

class BankAccount:
    def __init__(self, owner_name, balance=0):
        self.owner_name = owner_name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient balance for this withdrawal")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

print("Q2:")
account = BankAccount("Azlan", 10000)
account.deposit(5000)
account.withdraw(3000)
print("Balance after deposit and withdrawal:", account.get_balance())

try:
    account.withdraw(999999)
except ValueError as e:
    print("Blocked as expected:", e)
print("-" * 50)


# ===================================================================
# Q3. Demonstrate the difference between instance and class
#     variables: track how many objects of a class have been
#     created.
# ===================================================================

class Trainee:
    total_trainees = 0   # class variable, shared counter

    def __init__(self, name):
        self.name = name         # instance variable, unique per object
        Trainee.total_trainees += 1

print("Q3:")
t1 = Trainee("Azlan")
t2 = Trainee("Ahmed")
t3 = Trainee("Usama")

print("Each trainee has their own name (instance variable):")
print(t1.name, t2.name, t3.name)
print("All trainees share the same total count (class variable):", Trainee.total_trainees)
print("-" * 50)


# ===================================================================
# Q4. Write a class with a private attribute, exposing it safely
#     through @property.
# ===================================================================

class Trainee2:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks   # private attribute

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if not (0 <= value <= 100):
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = value

print("Q4:")
ahmed = Trainee2("Ahmed", 95)
print("Marks via property getter:", ahmed.marks)

ahmed.marks = 88
print("Marks after property setter update:", ahmed.marks)

try:
    ahmed.marks = 999
except ValueError as e:
    print("Setter correctly blocked invalid marks:", e)
print("-" * 50)


# ===================================================================
# Q5. Add a @classmethod to a Person class that works as an
#     alternate constructor, e.g. Person.from_birth_year(name, year).
# ===================================================================

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls, name, birth_year):
        current_year = 2026
        age = current_year - birth_year
        return cls(name, age)

print("Q5:")
usama = Person("Usama", 25)
print(f"{usama.name} is {usama.age} years old (normal constructor)")

azlan_person = Person.from_birth_year("Azlan", 2001)
print(f"{azlan_person.name} is {azlan_person.age} years old (from_birth_year)")
print("-" * 50)


"""
END OF DAY 4 PRACTICE QUESTIONS

Quick recap of what each question reinforced:
Q1 -> basic class definition, __init__, and an instance method
Q2 -> encapsulation with a private balance, guarded by deposit/withdraw
Q3 -> class variable shared across all objects, used as a counter
Q4 -> a private attribute exposed safely through @property
Q5 -> @classmethod used as an alternate constructor
"""
