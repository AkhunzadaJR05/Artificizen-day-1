# Q6 - return the most frequent element in a list

def most_frequent(lst):
    freq = {}
    for item in lst:
        if item in freq:
            freq[item] += 1
        else:
            freq[item] = 1

    most_common = None
    highest = 0
    for item, count in freq.items():
        if count > highest:
            highest = count
            most_common = item

    return most_common


numbers = [4, 1, 2, 4, 3, 4, 2, 1, 4]
print("List:", numbers)
print("Most frequent:", most_frequent(numbers))

words = ["cat", "dog", "cat", "bird", "dog", "cat"]
print("List:", words)
print("Most frequent:", most_frequent(words))
