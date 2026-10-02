def gen(rng, size):
    half = [rng.randint(0, 9) for _ in range(size // 2)]
    mid = [rng.randint(0, 9)] if size % 2 else []
    vals = half + mid + half[::-1]
    if vals and rng.random() < 0.5:
        i = rng.randrange(len(vals))
        vals[i] = rng.randint(0, 9)        # usually breaks the palindrome
    return {"head": vals}
