def gen(rng, size):
    alpha = rng.choice(["a", "ab", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    if alpha == "a":
        return {"s": "a" * max(1, size // 4)}
    s = rng.choices(alpha, k=size)
    if size > 4 and rng.random() < 0.3:
        i = rng.randrange(size // 2)
        L = rng.randint(1, (size - i) // 2)
        s[i + L:i + 2 * L] = s[i:i + L][::-1]
    return {"s": "".join(s)}
