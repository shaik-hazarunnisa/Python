"""

10.	Change multiple values at once in the dictionary: info = {'a': 10, 'b': 20} so that both 'a' and 'b' become 100.

"""



info = {'a': 10, 'b': 20}
info.update({'a': 100, 'b': 100})
print(info)