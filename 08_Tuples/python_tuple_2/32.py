def tuple_product(t):
    result = 1
    for num in t:
        result *= num
    return result

t = (4, 3, 2, 2, -1, 18)
print(tuple_product(t))