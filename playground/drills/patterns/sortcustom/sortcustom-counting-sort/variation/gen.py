def gen(rng, size):
    colours = rng.choice([[0, 1, 2], [0, 2], [1, 2], [0]])
    return {"nums": [rng.choice(colours) for _ in range(size)]}
