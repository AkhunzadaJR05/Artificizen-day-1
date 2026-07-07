# Variables, data types and type casting

name = "Ahad"          # str
age = 21                # int
gpa = 3.66               # float
is_student = True       # bool
nothing = None           # None type

print(name, age, gpa, is_student, nothing)

# checking types
print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

# type casting
age_str = str(age)
print(age_str, type(age_str))

num_str = "45"
num_int = int(num_str)
print(num_int + 5)

price = "99.99"
price_float = float(price)
print(price_float * 2)

# careless casting fails, good to know
# x = int("hello")  -> this would throw ValueError

# bool casting
print(bool(0), bool(1), bool(""), bool("text"))
