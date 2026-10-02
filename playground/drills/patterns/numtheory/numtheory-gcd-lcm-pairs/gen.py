def gen(rng, size):
    pairs = []
    for _ in range(size):
        if rng.random() < 0.3:
            g = rng.randint(1, 1000)
            pairs.append([g * rng.randint(1, 1000), g * rng.randint(1, 1000)])
        else:
            pairs.append([rng.randint(1, 10**6), rng.randint(1, 10**6)])
    return {"pairs": pairs}
