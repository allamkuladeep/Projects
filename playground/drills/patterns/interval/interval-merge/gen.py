def gen(rng, size):
    span = rng.choice([20, 1000, 10**6])
    out = []
    for _ in range(size):
        a = rng.randint(0, span)
        b = min(span, a + rng.randint(0, max(1, span // max(1, size // 2 + 1))))
        out.append([a, b])
    return {"intervals": out}
