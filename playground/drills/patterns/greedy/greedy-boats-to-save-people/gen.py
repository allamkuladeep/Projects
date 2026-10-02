def gen(rng, size):
    n = max(1, size)
    limit = rng.randint(1, rng.choice([5, 100, 30000]))
    people = [rng.randint(1, limit) for _ in range(n)]
    return {"people": people, "limit": limit}
