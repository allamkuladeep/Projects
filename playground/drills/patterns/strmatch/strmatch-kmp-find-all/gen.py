def gen(rng, size):
    alpha = rng.choice(["a", "ab", "abc"])
    unit = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 4)))
    if rng.random() < 0.5:
        text = (unit * (size // len(unit) + 1))[:size]
    else:
        text = "".join(rng.choice(alpha) for _ in range(size))
    m = rng.randint(1, min(200, max(1, size // 3 + 1)))
    if text and rng.random() < 0.7:
        st = rng.randint(0, max(0, len(text) - 1))
        pattern = text[st:st + m] or text[-1]
    else:
        pattern = "".join(rng.choice(alpha) for _ in range(m))
    return {"text": text, "pattern": pattern}
