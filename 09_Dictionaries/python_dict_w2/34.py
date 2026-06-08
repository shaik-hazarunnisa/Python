def sort_by_index(dicts, index):
    return sorted(dicts, key=lambda d: d['a'][index])


# Test
dicts = [{'a': [5,1]}, {'a': [3,4]}, {'a': [7,0]}]
index = 1

print(sort_by_index(dicts, index))
