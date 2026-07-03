"""
DAY 4 - TOPIC 5: ENCAPSULATION
=================================
public, _protected, __private conventions

Encapsulation means bundling data and the methods that work on that
data together inside a class, and controlling how much of that data
is directly exposed to the outside world. Python does not have true
strict privacy like some other languages, it relies on naming
conventions that developers are expected to respect.

There are three levels:
1. public       -> name              (no restriction at all)
2. _protected   -> _name             (a hint, "internal use, be careful")
3. __private    -> __name            (name mangled, harder to access directly)
"""

# -----------------------------------------------------------------
# 1. PUBLIC ATTRIBUTES (the default)
# -----------------------------------------------------------------
# No underscore at all. Anyone can read or change these freely from
# outside the class.

class Trainee:
    def __init__(self, name, city):
        self.name = name    # public
        self.city = city    # public

azlan = Trainee("Azlan", "Peshawar")
print(azlan.name)
azlan.name = "Azlan Khan"   # freely changeable from outside
print(azlan.name)


# -----------------------------------------------------------------
# 2. _PROTECTED ATTRIBUTES (single underscore)
# -----------------------------------------------------------------
# A single leading underscore is just a CONVENTION, a signal to other
# developers that says "this is meant for internal use inside the
# class or its subclasses, please do not touch it directly from
# outside". Python does not actually enforce this, it still works
# if you access it directly, it is just considered bad practice.

class BankAccount:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self._balance = balance   # protected, internal use intended

    def show_balance(self):
        print(f"{self.owner_name}'s balance: {self._balance}")

account = BankAccount("Ahmed", 5000)
account.show_balance()

# Technically still accessible, Python will not stop you, but doing
# this from outside the class is considered poor practice:
print("Directly accessing protected attribute (not recommended):", account._balance)


# -----------------------------------------------------------------
# 3. __PRIVATE ATTRIBUTES (double underscore, name mangling)
# -----------------------------------------------------------------
# A double leading underscore triggers "name mangling". Python
# internally renames the attribute to _ClassName__attribute, which
# makes it much harder (though technically still not impossible) to
# access accidentally from outside the class.

class SecureBankAccount:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self.__balance = balance   # private

    def show_balance(self):
        print(f"{self.owner_name}'s balance: {self.__balance}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient balance for this withdrawal")
        self.__balance -= amount

secure_account = SecureBankAccount("Usama", 10000)
secure_account.show_balance()
secure_account.deposit(2000)
secure_account.show_balance()
secure_account.withdraw(5000)
secure_account.show_balance()

# This line would raise an AttributeError, __balance is not directly
# reachable using its original name from outside the class:
# print(secure_account.__balance)

# Proof of name mangling, this does actually still work, showing that
# Python "hides" rather than truly forbids access:
print("Name-mangled access (only for demonstration, never do this):",
      secure_account._SecureBankAccount__balance)


# -----------------------------------------------------------------
# 4. WHY BOTHER WITH ENCAPSULATION AT ALL
# -----------------------------------------------------------------
# Without it, anyone could do something like:
#   secure_account.__balance = -999999
# and completely break the account's integrity, bypassing every
# safety check written inside deposit() and withdraw(). By keeping
# the data private and only allowing controlled access through
# methods, the class can guarantee its own rules are always followed.

class BankAccountNoProtection:
    def __init__(self, balance):
        self.balance = balance   # fully public, no protection at all

risky_account = BankAccountNoProtection(5000)
risky_account.balance = -999999   # nothing stops this, which is the problem
print("Risky account balance after direct tampering:", risky_account.balance)


# -----------------------------------------------------------------
# 5. PRACTICE QUESTION FROM THE PLAN:
# "Create a BankAccount class with deposit() and withdraw() methods;
#  prevent withdrawals beyond the balance."
# -----------------------------------------------------------------

class BankAccount:
    def __init__(self, owner_name, balance=0):
        self.owner_name = owner_name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient balance for this withdrawal")
        self.__balance -= amount
        print(f"Withdrew {amount}. New balance: {self.__balance}")

    def get_balance(self):
        return self.__balance

azlan_account = BankAccount("Azlan", 10000)
azlan_account.deposit(5000)
azlan_account.withdraw(3000)

try:
    azlan_account.withdraw(999999)   # more than the balance, should fail
except ValueError as e:
    print("Withdrawal blocked:", e)

print("Final balance:", azlan_account.get_balance())


"""
SUMMARY NOTES:
- public (name): fully open, accessible from anywhere.
- _protected (_name): a convention meaning "internal use", still
  technically accessible from outside, but should not be touched
  directly by outside code.
- __private (__name): name-mangled by Python to
  _ClassName__name, much harder to access by accident from outside.
- Encapsulation protects an object's internal data, forcing changes
  to go through controlled methods like deposit() and withdraw(),
  which can enforce rules and prevent invalid states.
"""
