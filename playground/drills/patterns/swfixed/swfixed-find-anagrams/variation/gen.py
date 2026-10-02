def gen(rng, size):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    s = "".join(rng.choice(alpha) for _ in range(size))
    m = rng.randint(1, 10)
    if size >= m and rng.random() < 0.5:
        i = rng.randint(0, size - m)
        letters = list(s[i:i + m])
        rng.shuffle(letters)
        p = "".join(letters)
    else:
        p = "".join(rng.choice(alpha) for _ in range(m))
    return {"p": p, "s": s}
