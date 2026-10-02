def check(inp, got, expected):
    n, edges = inp["n"], inp["edges"]
    if not isinstance(got, list):
        return "expected a list of edge indices"
    if any(type(i) is not int or not 0 <= i < len(edges) for i in got):
        return "every entry must be a valid index into edges"
    if len(set(got)) != len(got):
        return "an edge index appears twice"
    if len(got) != n - 1:
        return f"a spanning tree on {n} nodes has {n - 1} edges, got {len(got)}"
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in got:
        u, v = edges[i][0], edges[i][1]
        ru, rv = find(u), find(v)
        if ru == rv:
            return f"edge {i} closes a cycle"
        parent[ru] = rv
    have = sum(edges[i][2] for i in got)
    want = sum(edges[i][2] for i in expected)
    if have != want:
        return f"total weight {have} is not minimal (expected {want})"
    return True
