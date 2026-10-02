def gen(rng, size):
    n = max(1, size)
    shape = rng.choice(["random", "up", "down", "zigzag"])
    nums = [rng.randint(-10**9, 10**9)]
    steps = rng.choices(range(1, 1001), k=n)
    dirs = rng.choices((1, -1), k=n)
    for i in range(1, n):
        if shape == "up":
            d = 1
        elif shape == "down":
            d = -1
        elif shape == "zigzag":
            d = 1 if i % 2 else -1
        else:
            d = dirs[i]
        step = steps[i]
        v = nums[-1] + d * step
        if not -10**9 <= v <= 10**9:
            v = nums[-1] - d * step
        nums.append(v)
    return {"nums": nums}
