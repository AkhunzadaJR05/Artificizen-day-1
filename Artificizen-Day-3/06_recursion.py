"""
DAY 3 - TOPIC 6: RECURSION
============================
A function that calls itself to solve smaller pieces of the same problem.

Every recursive function needs two things:
1. A BASE CASE: the condition where the function stops calling itself.
   Without this, the function would call itself forever and Python
   would eventually crash with a RecursionError.
2. A RECURSIVE CASE: where the function calls itself again, but with a
   smaller or simpler version of the original problem, moving it closer
   to the base case each time.

Think of it like Abdul Ahad asking Azlan to count how many students are
in a line behind him. Azlan looks at the person right behind him and
asks that person the same question, "how many are behind you?", and
so on down the line, until the very last person says "zero, nobody is
behind me" (the base case). Then each person adds one to the answer
they received and passes it back up the line.
"""

# -----------------------------------------------------------------
# 1. CLASSIC EXAMPLE: FACTORIAL
# -----------------------------------------------------------------
# factorial(n) = n * (n-1) * (n-2) * ... * 1
# factorial(0) = 1   <- base case

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:      # base case
        return 1
    return n * factorial(n - 1)   # recursive case

print("Factorial of 5:", factorial(5))    # 5*4*3*2*1 = 120
print("Factorial of 0:", factorial(0))    # 1


# Tracing factorial(4) step by step, to make the flow clear:
# factorial(4)
#   -> 4 * factorial(3)
#        -> 3 * factorial(2)
#             -> 2 * factorial(1)
#                  -> returns 1   (base case reached)
#             -> returns 2 * 1 = 2
#        -> returns 3 * 2 = 6
#   -> returns 4 * 6 = 24


# -----------------------------------------------------------------
# 2. CLASSIC EXAMPLE: FIBONACCI SEQUENCE
# -----------------------------------------------------------------
# Each number is the sum of the two numbers before it.
# 0, 1, 1, 2, 3, 5, 8, 13, 21 ...
# fibonacci(0) = 0   <- base case
# fibonacci(1) = 1   <- base case

def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

fib_series = [fibonacci(i) for i in range(10)]
print("First 10 Fibonacci numbers:", fib_series)


# -----------------------------------------------------------------
# 3. RECURSION VS LOOP (both solve the same problem)
# -----------------------------------------------------------------
# Recursion is elegant for problems that are naturally repetitive in
# a "smaller version of itself" way, but a simple loop is often more
# efficient in Python because recursion has function call overhead.

def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print("Factorial of 6 using a loop:", factorial_loop(6))
print("Factorial of 6 using recursion:", factorial(6))


# -----------------------------------------------------------------
# 4. A PRACTICAL RECURSION EXAMPLE: SUMMING NESTED DATA
# -----------------------------------------------------------------
# Recursion becomes genuinely useful for nested structures, like
# calculating the total fee across a nested list of branches and
# students at Artificizen.

fee_structure = [
    15000,
    [20000, 18000],
    [12000, [10000, 9000]],
    17000
]

def total_fees(data):
    total = 0
    for item in data:
        if isinstance(item, list):
            total += total_fees(item)   # recursive call for nested lists
        else:
            total += item               # base case, plain number
    return total

print("Total fees across all branches:", total_fees(fee_structure))


# -----------------------------------------------------------------
# 5. WHAT HAPPENS WITHOUT A BASE CASE (do not actually run this)
# -----------------------------------------------------------------
# def broken_countdown(n):
#     print(n)
#     broken_countdown(n - 1)     # no base case, this never stops
# broken_countdown(5)
# This will eventually raise: RecursionError: maximum recursion depth exceeded


# -----------------------------------------------------------------
# 6. RECURSION DEPTH LIMIT
# -----------------------------------------------------------------
# Python has a default recursion limit (usually 1000) to protect
# against infinite recursion crashing the interpreter.

import sys
print("Python's default recursion limit:", sys.getrecursionlimit())


"""
SUMMARY NOTES:
- Every recursive function needs a base case (to stop) and a
  recursive case (that moves closer to the base case).
- factorial and fibonacci are the two classic teaching examples.
- Recursion is great for naturally nested or repetitive problems,
  but a simple loop is often faster and easier to read for simple
  counting tasks.
- Forgetting the base case leads to a RecursionError once Python
  hits its recursion depth limit.
"""
