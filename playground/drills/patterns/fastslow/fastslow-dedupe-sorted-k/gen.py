def gen(rng, size):
    spread = rng.choice([1, 3, max(1, size // 4), 10**4])
    nums = sorted(rng.randint(-spread, spread) for _ in range(size))
    nums = [max(-10**4, min(10**4, x)) for x in nums]
    return {"nums": nums, "k": rng.randint(1, 4)}
