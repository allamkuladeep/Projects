def _sub_multiset(sample, pool):
    left = {}
    for x in pool:
        left[x] = left.get(x, 0) + 1
    for x in sample:
        if type(x) is not int or left.get(x, 0) == 0:
            return False
        left[x] -= 1
    return True


def check(inp, got, expected):
    stream = inp.get("stream") or []
    k = inp.get("k") or 0
    want = min(k, len(stream))
    if not isinstance(got, list):
        return f"expected a list of {want} sampled values, got {type(got).__name__}"
    if len(got) != want:
        return f"expected exactly min(k, len(stream)) = {want} values, got {len(got)}"
    if not _sub_multiset(got, stream):
        return "the sample must be drawn from the stream (each stream position used at most once)"
    return True
