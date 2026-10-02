def gen(rng, size):
    return {"n": rng.choice([rng.randint(1, max(1, size)), rng.randint(1, 2**31 - 1)])}
