def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[[] for _ in range(m + 1)] for _ in range(n + 1)]

    for i in range(n):
        for j in range(m):
            if a[i] == b[j]:
                dp[i + 1][j + 1] = dp[i][j] + [a[i]]
            else:
                dp[i + 1][j + 1] = dp[i][j + 1] if len(dp[i][j + 1]) > len(dp[i + 1][j]) else dp[i + 1][j]

    return dp[n][m]

list1 = [1, 3, 4, 1, 2, 3, 4, 1]
list2 = [3, 4, 1, 2, 1, 3]

print(lcs(list1, list2))