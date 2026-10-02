def gen(rng, size):
    n = max(1, size - 1)                # values 1..n, length n + 1
    dup = rng.randint(1, n)
    copies = rng.choice([2, 2, rng.randint(2, n + 1)])
    others = [v for v in range(1, n + 1) if v != dup]
    rest = rng.sample(others, n + 1 - copies)
    nums = rest + [dup] * copies
    rng.shuffle(nums)
    return {"nums": nums}
