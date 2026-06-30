# Q3 - print fibonacci series up to n terms

n = int(input("How many terms? "))

a, b = 0, 1
count = 0

print("Fibonacci series:")
while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1

print()  # just for a clean newline at the end
