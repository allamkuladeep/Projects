def gen(rng, size):
    rows = size
    cols = rng.randint(max(1, size // 2), size)
    top = rng.choice([9, 1000])
    return {"grid": [rng.choices(range(top + 1), k=cols) for _ in range(rows)]}
