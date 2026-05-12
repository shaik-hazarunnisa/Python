def frequency(t):
    freq = {}
    for x in t:
        freq[x] = freq.get(x, 0) + 1
    return freq

t = (1, 2, 2, 3, 3, 3)
print(frequency(t))