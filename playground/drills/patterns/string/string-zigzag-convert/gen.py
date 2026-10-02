def gen(rng, size):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    s = "".join(rng.choice(letters) for _ in range(size))
    num_rows = rng.choice([1, 2, 3, rng.randint(1, 12), rng.randint(1, max(1, min(1000, size + 1)))])
    return {"s": s, "num_rows": num_rows}
