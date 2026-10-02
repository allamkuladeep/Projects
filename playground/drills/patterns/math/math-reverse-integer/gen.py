def gen(rng, size):
    hi = 10**size - 1
    x = rng.randint(0, hi)
    if rng.random() < 0.3:
        x = x // 10 * 10                      # trailing zero
    if rng.random() < 0.5:
        x = -x
    return {"x": max(-2**31, min(2**31 - 1, x))}
