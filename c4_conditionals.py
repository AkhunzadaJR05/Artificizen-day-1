# Conditionals - if/elif/else, nested, ternary

marks = 72

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"

print("Grade:", grade)

# nested conditions
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Need an ID")
else:
    print("Too young")

# ternary expression (one liner if/else)
status = "Adult" if age >= 18 else "Minor"
print(status)

# another small ternary example
num = -5
sign = "positive" if num > 0 else "negative" if num < 0 else "zero"
print(sign)
