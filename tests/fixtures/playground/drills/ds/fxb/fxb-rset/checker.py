def check(inp, got, expected):
    ops, args = inp["ops"], inp["args"]
    if not isinstance(got, list) or len(got) != len(ops):
        return f"expected {len(ops)} op outputs"
    live = set()
    for k in range(1, len(ops)):
        op, a, g = ops[k], args[k], got[k]
        if op == "insert":
            want = a[0] not in live
            live.add(a[0])
            if type(g) is not bool or g != want:
                return f"op {k}: insert({a[0]}) should return {want}"
        elif op == "remove":
            want = a[0] in live
            live.discard(a[0])
            if type(g) is not bool or g != want:
                return f"op {k}: remove({a[0]}) should return {want}"
        elif op == "get_random":
            if type(g) is not int or g not in live:
                return f"op {k}: get_random() returned {g!r}, not a member"
    return True
