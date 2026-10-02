def gen(rng, size):
    n = max(1, size)
    head = [rng.randint(-100, 100) for _ in range(n)]
    left = rng.randint(1, n)
    right = rng.choice([left, n, rng.randint(left, n)])
    return {"head": head, "left": left, "right": right}
