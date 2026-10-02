def gen(rng, size):
    top = rng.choice([5, 1000, 10**5])
    return {"nums": rng.choices(range(1, top + 1), k=size)}
