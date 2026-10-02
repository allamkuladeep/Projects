def gen(rng, size):
    rows = size
    cols = rng.randint(max(1, size // 2), size)
    p = rng.choice([0.5, 0.8, 0.95])
    return {"matrix": [[1 if rng.random() < p else 0 for _ in range(cols)] for _ in range(rows)]}
