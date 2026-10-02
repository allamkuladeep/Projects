def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([1, 2, 3, 6, n])
    zero = rng.choice([0.0, 0.05, 0.3])
    nums = [0 if rng.random() < zero else rng.randint(0, hi) for _ in range(n)]
    return {"nums": nums}
