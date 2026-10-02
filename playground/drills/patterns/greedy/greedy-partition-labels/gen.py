def gen(rng, size):
    n = max(1, size)
    letters = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([1, 3, 10, 26])]
    if rng.random() < 0.5:
        # blocks of disjoint alphabets give several parts
        s = []
        pool = list(letters)
        rng.shuffle(pool)
        while len(s) < n:
            k = rng.randint(1, max(1, len(pool) // 3))
            block = pool[:k]
            pool = pool[k:] + block
            s.extend(rng.choice(block) for _ in range(rng.randint(1, max(1, n // 4))))
        s = "".join(s[:n])
    else:
        s = "".join(rng.choice(letters) for _ in range(n))
    return {"s": s}
