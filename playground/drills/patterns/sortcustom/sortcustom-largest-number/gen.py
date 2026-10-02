def gen(rng, size):
    mode = rng.random()
    if mode < 0.1:
        nums = [0] * size
    elif mode < 0.5:
        base = [rng.randint(1, 99) for _ in range(3)]
        nums = [int(str(rng.choice(base)) * rng.randint(1, 3)) for _ in range(size)]
    else:
        nums = [rng.choice([0, rng.randint(0, 9), rng.randint(0, 999), rng.randint(0, 10**9)]) for _ in range(size)]
    return {"nums": nums}
