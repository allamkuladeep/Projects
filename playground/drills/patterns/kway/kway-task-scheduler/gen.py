def gen(rng, size):
    t = max(1, size)
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:rng.randint(1, 26)]
    weights = [rng.randint(1, 30) for _ in letters]
    tasks = rng.choices(letters, weights=weights, k=t)
    return {"tasks": tasks, "n": rng.choice([0, 1, 2, rng.randint(0, 100)])}
