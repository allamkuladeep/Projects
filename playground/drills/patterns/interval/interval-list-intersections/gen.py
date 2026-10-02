def gen(rng, size):
    span = rng.choice([40, 1000, 10**6])

    def one():
        m = rng.randint(0, size)
        pts = sorted(rng.sample(range(span + 1), min(span + 1, 2 * m)))
        return [[pts[i], pts[i + 1]] for i in range(0, len(pts) - 1, 2)]

    return {"first": one(), "second": one()}
