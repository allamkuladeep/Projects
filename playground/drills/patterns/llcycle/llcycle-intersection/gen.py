def gen(rng, size):
    total = size
    cuts = sorted(rng.randint(0, total) for _ in range(2))
    parts = [cuts[0], cuts[1] - cuts[0], total - cuts[1]]
    rng.shuffle(parts)
    la, lb, lc = parts
    if rng.random() < 0.25:
        la, lb, lc = la + lc // 2, lb + lc - lc // 2, 0
    def vals(k):
        return [rng.randint(1, 9) for _ in range(k)]
    return {"a_prefix": vals(la), "b_prefix": vals(lb), "common": vals(lc)}
