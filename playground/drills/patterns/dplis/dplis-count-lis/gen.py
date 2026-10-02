def gen(rng, size):
    r = rng.random()
    if r < 0.2:
        nums = []
        for k in range(size):
            nums.append(2 * (k // 2) + (1 - k % 2))
        return {"nums": nums}
    span = rng.choice([3, 50, 10**6])
    return {"nums": [rng.randint(-span, span) for _ in range(size)]}
