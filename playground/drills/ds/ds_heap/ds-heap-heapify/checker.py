def check(inp, got, expected):
    nums = inp["nums"]
    if not isinstance(got, list) or len(got) != len(nums):
        return f"expected nums to stay a list of length {len(nums)}"
    if not all(type(x) is int for x in got):
        return "expected nums to contain only ints"
    if sorted(got) != sorted(nums):
        return "nums is not a permutation of the input"
    for i in range(1, len(got)):
        p = (i - 1) // 2
        if got[p] > got[i]:
            return f"heap property broken at index {i}: parent nums[{p}]={got[p]} > nums[{i}]={got[i]}"
    return True
