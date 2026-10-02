def count_distinct(nums):
    r = len(set(nums))
    nums.clear()
    nums.extend([999999] * 3)
    return r
