def gen(rng, size):
    chars = []
    long_runs = rng.random() < 0.5
    while len(chars) < size:
        run = rng.randint(1, 120) if long_runs and rng.random() < 0.3 else rng.randint(1, 4)
        chars.extend([rng.choice("abc")] * run)
    return {"chars": chars[:size]}
