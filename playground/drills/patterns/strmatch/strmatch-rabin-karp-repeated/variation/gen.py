def gen(rng, size):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    text = "".join(rng.choice(alpha) for _ in range(size))
    m = rng.randint(1, min(100, max(1, size // 2 + 1)))
    if text and rng.random() < 0.6:
        st = rng.randint(0, len(text) - 1)
        pattern = text[st:st + m]
    else:
        pattern = "".join(rng.choice(alpha) for _ in range(m))
    return {"text": text, "pattern": pattern}
