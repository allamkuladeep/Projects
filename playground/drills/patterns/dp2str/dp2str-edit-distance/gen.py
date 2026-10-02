def gen(rng, size):
    alpha = rng.choice(["ab", "abcd", "abcdefghijklmnopqrstuvwxyz"])
    a = "".join(rng.choices(alpha, k=size))
    if rng.random() < 0.5:
        b = list(a)
        for _ in range(rng.randint(0, max(1, size // 4))):
            op = rng.randrange(3)
            if op == 0 and b:
                del b[rng.randrange(len(b))]
            elif op == 1 and len(b) < 200:
                b.insert(rng.randint(0, len(b)), rng.choice(alpha))
            elif b:
                b[rng.randrange(len(b))] = rng.choice(alpha)
        b = "".join(b)
    else:
        b = "".join(rng.choices(alpha, k=rng.randint(0, size)))
    return {"a": a, "b": b}
