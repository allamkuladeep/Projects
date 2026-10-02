def gen(rng, size):
    B = max(2, size)
    def rect():
        x1 = rng.randint(-B, B)
        y1 = rng.randint(-B, B)
        return [x1, y1, rng.randint(x1, B), rng.randint(y1, B)]
    a = rect()
    b = rect() if rng.random() < 0.7 else list(a)
    return {"a": a, "b": b}
