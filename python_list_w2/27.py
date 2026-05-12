#Task: Write a Python function to remove duplicates from a list while preserving the original order of the remaining elements.
#Sample input: [1, 2, 2, 3, 4, 4, 5, 6, 5]
#Output: [1, 2, 3, 4, 5, 6]

def remove_duplicates(lst):
    seen = set()
    result = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

data = [1, 2, 2, 3, 4, 4, 5, 6, 5]
print(remove_duplicates(data))