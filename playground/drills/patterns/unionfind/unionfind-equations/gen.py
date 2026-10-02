def gen(rng, size):
    k = rng.randint(1, 26)
    letters = "abcdefghijklmnopqrstuvwxyz"[:k]
    groups = rng.randint(1, k)
    g = {c: rng.randrange(groups) for c in letters}
    eqs = []
    for _ in range(max(1, size)):
        a, b = rng.choice(letters), rng.choice(letters)
        eqs.append(a + ("==" if g[a] == g[b] else "!=") + b)
    if rng.random() < 0.5:
        a, b = rng.choice(letters), rng.choice(letters)
        eqs.insert(rng.randrange(len(eqs) + 1), a + rng.choice(["==", "!="]) + b)
    return {"equations": eqs[:500]}
