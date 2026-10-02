def gen(rng, size):
    return {"digits": "".join(rng.choice("23456789") for _ in range(size))}
