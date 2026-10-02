def gen(rng, size):
    total = max(1, size)
    la = rng.choice([0, total, rng.randint(0, total), rng.randint(0, max(0, total // 20))])
    lb = total - la
    spread = rng.choice([3, 100, 10**6])
    off_a = rng.randint(-10**6 + spread, 10**6 - spread) if spread < 10**6 else 0
    off_b = rng.randint(-10**6 + spread, 10**6 - spread) if spread < 10**6 else 0
    def side(k, off):
        lo, hi = max(-10**6, off - spread), min(10**6, off + spread)
        return sorted(rng.choices(range(lo, hi + 1), k=k))
    return {"a": side(la, off_a), "b": side(lb, off_b)}
