def tuple_to_int(t):
    return int(''.join(str(x) for x in t))

t = (1, 2, 3)
print(tuple_to_int(t))