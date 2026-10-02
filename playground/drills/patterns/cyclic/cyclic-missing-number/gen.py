def gen(rng, size):
    vals = list(range(size + 1))
    vals.pop(rng.randrange(size + 1))
    rng.shuffle(vals)
    return {"nums": vals}
