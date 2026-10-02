def gen(rng, size):
    hi = rng.choice([5, 50, 1000])
    mags = rng.choices(range(1, hi + 1), k=size)
    signs = rng.choices((1, -1), k=size)
    return {"asteroids": [m * s for m, s in zip(mags, signs)]}
