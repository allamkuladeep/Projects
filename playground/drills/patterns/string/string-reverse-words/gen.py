def gen(rng, size):
    letters = "abcdefghijklmnopqrstuvwxyz"
    words = ["".join(rng.choice(letters) for _ in range(rng.randint(1, 6))) for _ in range(size)]
    parts = [" " * rng.randint(0, 2)]
    for w in words:
        parts.append(w)
        parts.append(" " * rng.randint(1, 3))
    if rng.random() < 0.5 and len(parts) > 1:
        parts[-1] = ""
    return {"s": "".join(parts)}
