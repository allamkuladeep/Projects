def _shape(rng, size):
    if size == 0:
        return 0, 0
    r = rng.randint(1, max(1, min(size, int(size ** 0.5) * 2)))
    return r, max(1, size // r)


def gen(rng, size):
    r, c = _shape(rng, size)
    rate = rng.choice([0.0, 0.0005, 0.005, 0.05])
    vals = [v for v in range(-9, 10) if v != 0]
    return {"matrix": [[0 if rng.random() < rate else rng.choice(vals) for _ in range(c)] for _ in range(r)]}
