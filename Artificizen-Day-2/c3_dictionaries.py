# Dictionaries - methods, dict comprehensions

student = {
    "name": "Usman",
    "age": 22,
    "city": "Peshawar",
    "marks": 85
}

# accessing values
print(student["name"])
print(student.get("age"))        # safer, returns None if key missing
print(student.get("gpa", 0.0))  # default value if key not found

# keys, values, items
print(student.keys())
print(student.values())
print(student.items())

# updating
student["marks"] = 90
student.update({"age": 23, "city": "Islamabad"})
print(student)

# adding new key
student["gpa"] = 3.7
print(student)

# removing
removed = student.pop("city")
print("removed:", removed)
print(student)

# looping through dict
for key, value in student.items():
    print(f"{key}: {value}")

# dict comprehension
numbers = [1, 2, 3, 4, 5]
squared = {n: n**2 for n in numbers}
print(squared)

# filter in dict comprehension
high_marks = {k: v for k, v in student.items() if isinstance(v, int) and v > 50}
print(high_marks)

# nested dict
employees = {
    "E01": {"name": "Bilal", "dept": "IT"},
    "E02": {"name": "Hira", "dept": "HR"}
}
print(employees["E01"]["name"])
