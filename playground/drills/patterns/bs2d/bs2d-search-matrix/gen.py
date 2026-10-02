def gen(rng, size):
    cells = max(1, size)
    m = rng.randint(1, cells)
    n = max(1, cells // m)
    total = m * n
    step = rng.choice([1, 3, 1000])
    v = rng.randint(-10**8, 10**8)
    flat = []
    for d in rng.choices(range(1, step + 1), k=total):
        v += d
        flat.append(v)
    matrix = [flat[i * n:(i + 1) * n] for i in range(m)]
    target = rng.choice(flat) if rng.random() < 0.5 else rng.randint(flat[0] - 5, flat[-1] + 5)
    return {"matrix": matrix, "target": target}
