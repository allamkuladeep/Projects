def gen(rng, size):
    span = rng.choice([20, 1000, 10**6])
    longest = max(1, span // rng.choice([1, 10, 100]))
    out = []
    for _ in range(size):
        s = rng.randint(0, span - 1)
        out.append([s, min(span, s + rng.randint(1, longest))])
    return {"intervals": out}
