def sort_nested_dict(d):
    result = {}

    for outer_key, inner_dict in d.items():
        sorted_items = sorted(inner_dict.items(), key=lambda item: item[1])
        result[outer_key] = sorted_items

    return result

d = {'group1': {'b': 2, 'a': 1}, 'group2': {'c': 3, 'd': 0}}
print(sort_nested_dict(d))