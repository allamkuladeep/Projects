def _shape(rng, size):
    if size == 0:
        return 0, 0
    r = rng.randint(1, max(1, min(size, int(size ** 0.5) * 2)))
    return r, max(1, size // r)


def gen(rng, size):
    r, c = _shape(rng, size)
    return {"matrix": [[rng.randint(-1000, 1000) for _ in range(c)] for _ in range(r)]}
