# Strings - methods, immutability

s = "  Hello, World!  "

# strip whitespace
print(s.strip())      # both sides
print(s.lstrip())     # left only
print(s.rstrip())     # right only

s = s.strip()

# case methods
print(s.upper())
print(s.lower())
print(s.title())

# find and count
print(s.find("World"))      # returns index, -1 if not found
print(s.find("xyz"))
print(s.count("l"))

# replace
print(s.replace("World", "Pakistan"))

# split and join
sentence = "Lahore Karachi Peshawar Islamabad"
cities = sentence.split()   # splits on whitespace by default
print(cities)

csv_line = "Ali,22,Lahore"
parts = csv_line.split(",")
print(parts)

# join - opposite of split
joined = " | ".join(cities)
print(joined)

# check methods
print("hello".startswith("he"))
print("hello".endswith("lo"))
print("hello123".isalnum())
print("hello".isalpha())
print("1234".isdigit())

# strings are immutable
name = "Ahad"
# name[0] = "B"   -> TypeError

# but you can create a new string from it
name = "B" + name[1:]
print(name)

# string as sequence
word = "Python"
for ch in word:
    print(ch, end=" ")
print()
