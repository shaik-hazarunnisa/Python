yesterday = [1, 2, 3, 4]
today = [1, 4, 2]

missing = set(yesterday) - set(today)
print(list(missing)[0])