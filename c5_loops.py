# Loops - for, while, range(), break/continue/pass, loop else

# basic for loop with range
for i in range(5):
    print("i =", i)

print("---")

# range with start, stop, step
for i in range(2, 10, 2):
    print(i)

print("---")

# while loop
count = 0
while count < 5:
    print("count is", count)
    count += 1

print("---")

# break example - stop loop early
for i in range(10):
    if i == 5:
        break
    print(i)

print("---")

# continue example - skip current iteration
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

print("---")

# pass - does nothing, just a placeholder
for i in range(3):
    if i == 1:
        pass  # TODO: handle this case later
    print(i)

print("---")

# loop else - runs if loop completes without break
for i in range(5):
    print(i)
else:
    print("loop finished without break")

# this one breaks, so else won't run
for i in range(5):
    if i == 2:
        break
    print(i)
else:
    print("this won't print")
