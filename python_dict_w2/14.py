d = {'x': 100, 'y': 200}
value = 200

key = next(k for k, v in d.items() if v == value)

print(f"Key for value {value}: '{key}'")