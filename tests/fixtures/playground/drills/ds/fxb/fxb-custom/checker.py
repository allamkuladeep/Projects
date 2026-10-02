def check(inp, got, expected):
    n, edges = inp["n"], inp["edges"]
    if not isinstance(got, list) or len(got) != n:
        return f"expected a list of {n} node ids"
    if any(type(x) is not int for x in got) or sorted(got) != list(range(n)):
        return "not a permutation of 0..n-1"
    pos = {v: i for i, v in enumerate(got)}
    for u, v in edges:
        if pos[u] > pos[v]:
            return f"edge {u}->{v} is violated"
    return True
