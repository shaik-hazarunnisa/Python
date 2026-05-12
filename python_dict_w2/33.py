def sort_by_value_sum(d):
    return sorted(d.items(), key=lambda item: sum(item[1]))


# Test
d = {'x': [5,5], 'y': [1,2,3], 'z': [10]}
print(sort_by_value_sum(d))