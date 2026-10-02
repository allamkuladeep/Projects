def gen(rng, size):
    d = max(1, size)
    r = rng.random()
    if r < 0.15:
        n = 10 ** (d - 1)
    elif r < 0.3:
        n = 10 ** d - 1
    elif r < 0.4:
        n = int(str(rng.randint(1, 9)) * d)
    else:
        n = rng.randint(0 if d == 1 else 10 ** (d - 1), 10 ** d - 1)
    return {"n": n}
