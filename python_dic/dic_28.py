"""

28.	Explain (with code) the difference between a shallow copy and a deep copy using a nested dictionary. Show the effect of changing an inner list.



"""

import copy

original = {
    'name': 'ItemA',
    'values': [1, 2, 3]
}



shallow_copy = original.copy()

shallow_copy['values'].append(4)

print("Original:", original)
print("Shallow Copy:", shallow_copy)



deep_copy = copy.deepcopy(original)

deep_copy['values'].append(5)

print("Original:", original)
print("Deep Copy:", deep_copy)
