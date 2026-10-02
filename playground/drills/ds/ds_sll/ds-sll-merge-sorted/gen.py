def gen(rng, size):
    hi = rng.choice([3, 1000, 10**9])
    a = rng.randint(0, size)
    l1 = sorted(rng.randint(-hi, hi) for _ in range(a))
    l2 = sorted(rng.randint(-hi, hi) for _ in range(size - a))
    return {"l1": l1, "l2": l2}
