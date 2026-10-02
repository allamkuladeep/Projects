def check(inp, got, expected):
    ops = inp.get("ops") or []
    args = inp.get("args") or []
    if not isinstance(got, list) or len(got) != len(ops):
        return f"expected a list of {len(ops)} per-op results"
    original = list(args[0][0]) if args and args[0] else []
    want = sorted(original)
    for k in range(1, len(ops)):
        g = got[k]
        if not isinstance(g, list) or not all(type(x) is int for x in g):
            return f"op {k}: {ops[k]}() must return a list of ints, got {g!r}"
        if ops[k] == "reset":
            if g != original:
                return f"op {k}: reset() must return the original order {original}"
        elif sorted(g) != want:
            return f"op {k}: shuffle() must return a permutation of the original values"
    return True
