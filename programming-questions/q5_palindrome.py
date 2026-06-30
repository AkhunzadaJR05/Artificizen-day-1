# Q5 - check palindrome

s = input("Enter a string: ")
s = s.lower().replace(" ", "")  # ignore case and spaces

left = 0
right = len(s) - 1
is_palindrome = True

while left < right:
    if s[left] != s[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1

if is_palindrome:
    print("It's a palindrome")
else:
    print("Not a palindrome")
