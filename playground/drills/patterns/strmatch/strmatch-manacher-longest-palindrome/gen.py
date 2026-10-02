def gen(rng, size):
    alpha = rng.choice(["a", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    s = "".join(rng.choice(alpha) for _ in range(size))
    if size >= 4 and rng.random() < 0.4:
        h = rng.randint(1, size // 2)
        half = "".join(rng.choice(alpha) for _ in range(h))
        pal = half + rng.choice(["", rng.choice(alpha)]) + half[::-1]
        st = rng.randint(0, max(0, size - len(pal)))
        s = (s[:st] + pal + s[st + len(pal):])[:size]
    return {"s": s}
