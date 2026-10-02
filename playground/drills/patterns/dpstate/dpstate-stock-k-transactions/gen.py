def gen(rng, size):
    top = rng.choice([5, 100, 1000])
    k = rng.choice([0, 1, 2, rng.randint(0, 100)])
    return {"k": k, "prices": rng.choices(range(top + 1), k=size)}
