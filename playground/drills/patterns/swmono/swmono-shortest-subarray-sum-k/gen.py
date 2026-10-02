def gen(rng, size):
    B = rng.choice([10, 1000, 10**5])
    lo = -rng.choice([B, B // 2, B // 10])
    nums = [rng.randint(lo, B) for _ in range(size)]
    k = rng.randint(1, max(1, B * rng.choice([1, 3, 10, max(1, size // 4)])))
    return {"nums": nums, "k": k}
