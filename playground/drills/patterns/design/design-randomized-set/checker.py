def check(inp, got, expected):
    ops = inp.get("ops") or []
    args = inp.get("args") or []
    if not isinstance(got, list) or len(got) != len(ops):
        return f"expected a list of {len(ops)} per-op results"
    members = set()
    for k in range(1, len(ops)):
        op, a, g = ops[k], args[k], got[k]
        if op == "insert":
            want = a[0] not in members
            members.add(a[0])
            if not isinstance(g, (bool, int)) or g != want:
                return f"op {k}: insert({a[0]}) should return {want}, got {g!r}"
        elif op == "remove":
            want = a[0] in members
            members.discard(a[0])
            if not isinstance(g, (bool, int)) or g != want:
                return f"op {k}: remove({a[0]}) should return {want}, got {g!r}"
        elif op == "get_random":
            if type(g) is not int or g not in members:
                return f"op {k}: get_random() returned {g!r}, which is not in the set"
    return True
