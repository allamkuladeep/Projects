def gen(rng, size):
    top = rng.choice([5, 100, 1000])
    return {"prices": rng.choices(range(top + 1), k=size), "fee": rng.randint(0, top // 2)}
