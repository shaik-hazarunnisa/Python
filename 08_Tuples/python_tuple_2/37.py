def filter_tuples(lst):
    return [t for t in lst if len(t) == 3]

lst = [(1, 2, 3), (4, 5), (6, 7, 8)]
print(filter_tuples(lst))