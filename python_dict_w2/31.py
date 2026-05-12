def largest_group_by_digit_sum(nums):
    groups = {}

    for num in nums:
        digit_sum = sum(int(d) for d in str(num))
        
        groups[digit_sum] = groups.get(digit_sum, 0) + 1

    return max(groups.values())
nums = [11, 20, 12, 21, 3]
print(largest_group_by_digit_sum(nums))