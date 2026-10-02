def gen(rng, size):
    hi = rng.choice([3, 1000, 10**6])
    stream = [rng.randint(-hi, hi) for _ in range(size)]
    return {"stream": stream, "k": rng.choice([1, 2, 5, rng.randint(1, 50)])}
