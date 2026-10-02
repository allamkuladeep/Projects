def gen(rng, size):
    bias = rng.choice([0.5, 0.5, 0.6, 0.4])
    return {"s": "".join("(" if rng.random() < bias else ")" for _ in range(size))}
