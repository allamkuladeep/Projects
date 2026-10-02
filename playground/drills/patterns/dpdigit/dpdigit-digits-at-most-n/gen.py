def gen(rng, size):
    dd = max(1, size)
    digits = sorted(rng.sample("123456789", rng.randint(1, 9)))
    r = rng.random()
    if r < 0.3:
        n = int("".join(rng.choice(digits) for _ in range(dd)))
    elif r < 0.4:
        n = 10 ** (dd - 1)
    else:
        n = rng.randint(1 if dd == 1 else 10 ** (dd - 1), 10 ** dd - 1)
    return {"digits": digits, "n": n}
