def gen(rng, size):
    n = max(1, size)
    hi = rng.choice([3, 50, 10**4])
    points = [[rng.randint(-hi, hi), rng.randint(-hi, hi)] for _ in range(n)]
    return {"points": points, "k": rng.randint(1, n)}
