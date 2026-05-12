def lis_length(nums):
    n = len(nums)
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

data = [10, 22, 9, 33, 21, 50, 41, 60, 80]
print(lis_length(data))