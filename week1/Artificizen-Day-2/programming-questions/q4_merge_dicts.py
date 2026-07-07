# Q4 - merge two dicts, sum values if key exists in both

dict1 = {"a": 10, "b": 20, "c": 5}
dict2 = {"b": 15, "c": 25, "d": 30}

merged = dict1.copy()   # start with dict1

for key, value in dict2.items():
    if key in merged:
        merged[key] += value    # key in both, so sum them
    else:
        merged[key] = value     # new key, just add it

print("dict1:", dict1)
print("dict2:", dict2)
print("merged:", merged)
