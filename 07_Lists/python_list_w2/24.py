def kth_smallest(lst, k):
    return sorted(lst)[k-1]

data = [7, 10, 4, 3, 20, 15]
k = 3

print(kth_smallest(data, k))