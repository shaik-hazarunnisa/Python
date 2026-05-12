def pair_combinations(t1, t2):
    return [(x, y) for x in t1 for y in t2]

t1 = (1, 2)
t2 = (3, 4)

print(pair_combinations(t1, t2))
