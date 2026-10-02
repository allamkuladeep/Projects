def gen(rng, size):
    rows = size
    cols = rng.randint(max(1, size // 2), size)
    lo = rng.choice([-1000, -100, -10])
    hi = rng.choice([10, 100, 1000])
    return {"dungeon": [rng.choices(range(lo, hi + 1), k=cols) for _ in range(rows)]}
