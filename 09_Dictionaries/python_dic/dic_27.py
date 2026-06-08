"""

27.	Log Session a copy of original = {'car': 'red', 'bike': 'blue'}. Change the 'car' in the copy to 'green' and print both dictionaries.
Expected Output: Original remains unchanged.



"""
original = {'car': 'red', 'bike': 'blue'}
copy_dict = original.copy()

copy_dict['car'] = 'green'

print("Original:", original)
print("Copy:", copy_dict)