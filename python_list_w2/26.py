def union_intersection(list1, list2):
    union = list(set(list1) | set(list2))
    intersection = list(set(list1) & set(list2))
    return union, intersection

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

u, i = union_intersection(a, b)
print("Union:", u)
print("Intersection:", i)