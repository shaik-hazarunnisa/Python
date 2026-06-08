def tuple_sum(*tuples):
    return tuple(sum(values) for values in zip(*tuples))

t1 = (1, 2, 3, 4)
t2 = (3, 5, 2, 1)
t3 = (2, 2, 3, 1)

print(tuple_sum(t1, t2, t3))