def gen(rng, size):
    if rng.random() < 0.15:
        k = rng.randint(1, 10)
        return {"s": "a" * size, "p": "*" + "a*" * k + "b"}
    alpha = "ab" if rng.random() < 0.7 else "abc"
    s = "".join(rng.choices(alpha, k=size))
    p, i = [], 0
    while i < size:
        r = rng.random()
        if r < 0.15:
            p.append("*")
            i += rng.randint(0, 5)
        elif r < 0.3:
            p.append("?")
            i += 1
        else:
            p.append(s[i])
            i += 1
    if rng.random() < 0.5:
        p.append("*")
    p = p[:100]
    if p and rng.random() < 0.3:
        p[rng.randrange(len(p))] = rng.choice(alpha + "?*")
    return {"s": s, "p": "".join(p)}
