def gen(rng, size):
    n = max(1, rng.randint(size // 2, size))
    ups = []
    for _ in range(size):
        l = rng.randint(0, n - 1)
        ups.append([l, rng.randint(l, n - 1), rng.randint(-1000, 1000)])
    return {"n": n, "updates": ups}
