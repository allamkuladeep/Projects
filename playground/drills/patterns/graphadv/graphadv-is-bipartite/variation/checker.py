def check(inp, got, expected):
    n = inp["n"]
    if not isinstance(got, list):
        return "expected a list of colours"
    if expected == []:
        return True if got == [] else "the graph is not bipartite, so the answer is []"
    if len(got) != n or any(type(x) is not int or x not in (0, 1) for x in got):
        return f"expected {n} colours, each 0 or 1"
    for u, v in inp["edges"]:
        if got[u] == got[v]:
            return f"edge [{u}, {v}] joins two nodes of colour {got[u]}"
    return True
