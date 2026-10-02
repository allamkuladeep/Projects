def gen(rng, size):
    s = "".join(rng.choice("abc") for _ in range(size))
    m = rng.randint(1, 10)
    if size >= m and rng.random() < 0.6:
        i = rng.randint(0, size - m)
        letters = list(s[i:i + m])
        rng.shuffle(letters)
        p = "".join(letters)
    else:
        p = "".join(rng.choice("abc") for _ in range(m))
    return {"s": s, "p": p}
