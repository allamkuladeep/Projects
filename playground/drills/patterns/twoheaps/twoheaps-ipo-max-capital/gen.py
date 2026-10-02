def gen(rng, size):
    n = max(1, size)
    cap_hi = rng.choice([10, 1000, 10**5])
    profits = [rng.randint(0, 10**4) for _ in range(n)]
    capital = [rng.randint(0, cap_hi) for _ in range(n)]
    return {"k": rng.randint(1, n), "w": rng.randint(0, 100), "profits": profits, "capital": capital}
