def gen(rng, size):
    k = rng.randint(1, 6)
    top = rng.choice([10, 50, 500])
    coins = rng.sample(range(1, top + 1), min(k, top))
    if rng.random() < 0.2:
        coins = [c * 2 for c in coins if c * 2 <= 500] or [2]
    return {"coins": coins, "amount": size}
