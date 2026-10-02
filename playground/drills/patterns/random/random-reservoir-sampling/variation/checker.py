def check(inp, got, expected):
    nums = inp.get("nums") or []
    target = inp.get("target")
    if type(got) is not int:
        return f"expected an int index, got {type(got).__name__}"
    if not (0 <= got < len(nums)):
        return f"index {got} is out of range"
    if nums[got] != target:
        return f"nums[{got}] = {nums[got]}, not the target {target}"
    return True
