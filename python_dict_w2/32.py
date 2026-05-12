def sort_dict_keys_values(d):
    result = []
    
    for key in sorted(d.keys()):
        sorted_values = sorted(d[key])
        result.append((key, sorted_values))
    
    return result


# Test
d = {'c': [3,1], 'a': [2,4], 'b': [5,1]}
print(sort_dict_keys_values(d))