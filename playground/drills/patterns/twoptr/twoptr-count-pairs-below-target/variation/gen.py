def gen(rng, size):
    nums = sorted(rng.randint(-10**6, 10**6) for _ in range(size))
    a = rng.randint(-2 * 10**6, 2 * 10**6)
    b = a + rng.randint(0, 10**6)
    return {"nums": nums, "lo": a, "hi": min(b, 2 * 10**6)}
