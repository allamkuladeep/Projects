def check(inp, got, expected):
    ops = inp.get("ops") or []
    args = inp.get("args") or []
    if not isinstance(got, list) or len(got) != len(ops):
        return f"expected a list of {len(ops)} per-op results"
    weights = args[0][0] if args and args[0] else []
    for k in range(1, len(ops)):
        g = got[k]
        if type(g) is not int or not (0 <= g < len(weights)):
            return f"op {k}: pick_index() returned {g!r}, not an index in range"
        if weights[g] <= 0:
            return f"op {k}: pick_index() returned {g}, whose weight is 0"
    return True
