from collections import Counter


def check(inp, got, expected):
    edges = inp["edges"]
    if not isinstance(got, list):
        return "expected a list of nodes"
    if expected == []:
        return True if got == [] else "no Euler path exists, so the answer is []"
    if len(got) != len(edges) + 1:
        return f"an Euler path here has {len(edges) + 1} nodes, got {len(got)}"
    if any(type(x) is not int for x in got):
        return "nodes must be integers"
    left = Counter((u, v) for u, v in edges)
    for a, b in zip(got, got[1:]):
        if left[(a, b)] == 0:
            return f"step {a} -> {b} is not an unused edge"
        left[(a, b)] -= 1
    return True
