def gen(rng, size):
    if rng.random() < 0.15:
        k = rng.randint(1, 10)
        return {"s": "a" * size, "p": "a*" * k + "c"}
    alpha = "ab" if rng.random() < 0.7 else "abc"
    toks, parts, n, plen = [], [], 0, 0
    while n < size and plen < 98:
        r = rng.random()
        c = rng.choice(alpha)
        if r < 0.25:
            k = min(rng.randint(0, 3), size - n)
            toks.append(c + "*")
            parts.append(c * k)
        elif r < 0.35:
            k = min(rng.randint(0, 3), size - n)
            toks.append(".*")
            parts.append("".join(rng.choices(alpha, k=k)))
        elif r < 0.5:
            k = 1
            toks.append(".")
            parts.append(rng.choice(alpha))
        else:
            k = 1
            toks.append(c)
            parts.append(c)
        n += k
        plen += len(toks[-1])
    s = list("".join(parts))
    if s and rng.random() < 0.4:
        s[rng.randrange(len(s))] = rng.choice(alpha)
    return {"s": "".join(s), "p": "".join(toks)}
