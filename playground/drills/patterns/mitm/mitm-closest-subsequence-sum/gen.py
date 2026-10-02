def gen(rng, size):
    top = rng.choice([10, 10**4, 10**7])
    nums = [rng.randint(-top, top) for _ in range(size)]
    r = rng.random()
    if r < 0.4 and size:
        goal = sum(x for x in nums if rng.random() < 0.5) + rng.randint(-2, 2)
    else:
        goal = rng.randint(-10**9, 10**9) if r > 0.8 else rng.randint(-30 * top, 30 * top)
    return {"nums": nums, "goal": goal}
