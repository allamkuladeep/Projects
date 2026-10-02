def gen(rng, size):
    x = rng.getrandbits(size) if size else 0
    if rng.random() < 0.3:
        r = rng.getrandbits(size // 2) if size >= 2 else 1
        x = r * r + rng.choice([-1, 0, 0, 1]) if r else 0
    return {"x": max(0, min(2**62, x))}
