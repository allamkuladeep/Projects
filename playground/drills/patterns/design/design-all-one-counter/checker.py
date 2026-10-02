def check(inp, got, expected):
    ops = inp.get("ops") or []
    args = inp.get("args") or []
    if not isinstance(got, list) or len(got) != len(ops):
        return f"expected a list of {len(ops)} per-op results"
    counts = {}
    for k in range(1, len(ops)):
        op, a, g = ops[k], args[k], got[k]
        if op == "inc":
            counts[a[0]] = counts.get(a[0], 0) + 1
        elif op == "dec":
            c = counts.get(a[0], 0) - 1
            if c <= 0:
                counts.pop(a[0], None)
            else:
                counts[a[0]] = c
        elif op in ("get_max_key", "get_min_key"):
            if not counts:
                if g != "":
                    return f"op {k}: {op}() on an empty counter should return \"\", got {g!r}"
                continue
            target = max(counts.values()) if op == "get_max_key" else min(counts.values())
            if type(g) is not str or counts.get(g) != target:
                return f"op {k}: {op}() returned {g!r}; expected any key with count {target}"
    return True
