def gen(rng, size):
    k = rng.randint(1, 6)
    top = rng.choice([10, 50, 500])
    coins = rng.sample(range(1, top + 1), min(k, top))
    return {"coins": coins, "amount": size}
