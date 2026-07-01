# Q2 - count frequency of each word using a dictionary

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print("\nWord frequencies:")
for word, count in freq.items():
    print(f"  {word}: {count}")
