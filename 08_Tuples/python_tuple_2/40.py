def bitwise_operations(t1, t2):
    and_result = tuple(a & b for a, b in zip(t1, t2))
    xor_result = tuple(a ^ b for a, b in zip(t1, t2))
    return and_result, xor_result

t1 = (1, 2, 3)
t2 = (2, 2, 2)

and_res, xor_res = bitwise_operations(t1, t2)
print("AND:", and_res)
print("XOR:", xor_res)