def check(inp, got, expected):
    nums = inp["nums"]
    n = len(nums)
    if type(got) is not int:
        return f"expected an int index, got {type(got).__name__}"
    if not 0 <= got < n:
        return f"index {got} is out of range 0..{n - 1}"
    left = nums[got - 1] if got > 0 else None
    right = nums[got + 1] if got + 1 < n else None
    if left is not None and left >= nums[got]:
        return f"nums[{got}] = {nums[got]} is not greater than its left neighbour {left}"
    if right is not None and right >= nums[got]:
        return f"nums[{got}] = {nums[got]} is not greater than its right neighbour {right}"
    return True
