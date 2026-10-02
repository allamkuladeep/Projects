def gen(rng, size):
    if rng.random() < 0.15:
        k = rng.randint(2, 5)
        words = ["a" * j for j in range(1, k + 1)]
        s = "a" * (size - 1) + "b"
        return {"s": s, "words": words}
    alpha = "abc"[:rng.randint(1, 3)]
    words = set()
    for _ in range(rng.randint(1, 12)):
        words.add("".join(rng.choice(alpha) for _ in range(rng.randint(1, 6))))
    words = sorted(words)
    parts, n = [], 0
    while n < size:
        w = rng.choice(words)
        parts.append(w)
        n += len(w)
    s = list("".join(parts)[:size])
    if rng.random() < 0.5:
        s[rng.randrange(size)] = rng.choice("abc")
    return {"s": "".join(s), "words": words}
