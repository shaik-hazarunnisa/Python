d = {'m': 1, 'n': 2, 'o': 1}

result = {}
for k, v in d.items():
    result.setdefault(v, []).append(k)

print(result)