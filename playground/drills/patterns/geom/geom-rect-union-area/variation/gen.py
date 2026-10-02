def gen(rng, size):
    B = max(2, size)
    def rect():
        x1 = rng.randint(-B, B)
        y1 = rng.randint(-B, B)
        return [x1, y1, rng.randint(x1, B), rng.randint(y1, B)]
    a = rect()
    b = rect() if rng.random() < 0.8 else [a[2], a[1], a[2] + 1, a[3]]
    return {"a": a, "b": [min(v, 10**4) for v in b]}
