def gen(rng, size):
    n = max(1, size)
    cands = rng.sample(range(2, 41), n)
    return {"candidates": cands, "target": rng.randint(1, 30)}
