def gen(rng, size):
    dd = max(1, size)
    r = rng.random()
    if r < 0.15:
        n = 10 ** (dd - 1)
    elif r < 0.3:
        n = 10 ** dd - 1
    else:
        n = rng.randint(0 if dd == 1 else 10 ** (dd - 1), 10 ** dd - 1)
    return {"n": n, "d": rng.choice([0, 0, rng.randint(0, 9)])}
