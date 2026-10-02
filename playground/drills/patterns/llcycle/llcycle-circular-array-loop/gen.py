def gen(rng, size):
    n = max(1, size)
    mode = rng.choice(["small", "small", "big", "mostly_one_sign"])
    mags = rng.choices(range(1, 4) if mode == "small" else range(1, 1001), k=n)
    p_neg = 0.1 if mode == "mostly_one_sign" else 0.5
    signs = rng.choices((-1, 1), weights=(p_neg, 1 - p_neg), k=n)
    return {"nums": [m * s for m, s in zip(mags, signs)]}
