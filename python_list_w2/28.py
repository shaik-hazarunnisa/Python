def max_sum_subsequence(lst):
    positives = [x for x in lst if x > 0]
    return sum(positives) if positives else max(lst)

data = [2, -1, 2, 3, 4, -5]
print(max_sum_subsequence(data))