# Q2 - reverse a string without slicing or reverse()

text = input("Enter a string: ")

reversed_text = ""
i = len(text) - 1
while i >= 0:
    reversed_text += text[i]
    i -= 1

print("Reversed:", reversed_text)
