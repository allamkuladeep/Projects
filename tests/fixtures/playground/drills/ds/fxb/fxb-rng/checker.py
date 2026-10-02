from collections import Counter


def check(inp, got, expected):
    stream, k = inp["stream"], inp["k"]
    want = min(k, len(stream))
    if not isinstance(got, list) or len(got) != want:
        return f"expected a list of {want} items"
    if any(type(x) is not int for x in got):
        return "items must be ints taken from the stream"
    pool = Counter(stream)
    for x, c in Counter(got).items():
        if pool[x] < c:
            return f"{x} is not available {c} time(s) in the stream"
    return True
