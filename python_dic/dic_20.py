"""

20.	Write a program to remove key 'z' from d = {'x': 1, 'y': 2} only if it exists.


"""



d = {'x': 1, 'y': 2}
if 'z' in d:
    del d['z']
print(d)