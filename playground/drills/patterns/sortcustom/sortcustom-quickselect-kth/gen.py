def gen(rng, size):
    hi = rng.choice([0, 3, 100, 10**9])
    nums = [rng.randint(-hi, hi) for _ in range(size)]
    return {"nums": nums, "k": rng.randint(1, size)}
