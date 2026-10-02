def gen(rng, size):
    bits = rng.sample(range(30), size)
    return {"mask": sum(1 << b for b in bits)}
