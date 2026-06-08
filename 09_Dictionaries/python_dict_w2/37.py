def factors_frequency(nums):
    freq = {}

    for num in nums:
        for i in range(1, num + 1):
            if num % i == 0:
                freq[i] = freq.get(i, 0) + 1

    return freq


# Test
nums = [10, 15]
print(factors_frequency(nums))

