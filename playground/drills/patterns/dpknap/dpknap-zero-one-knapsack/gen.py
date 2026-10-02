def gen(rng, size):
    weights = [rng.randint(1, 30) for _ in range(size)]
    values = [rng.randint(0, 1000) for _ in range(size)]
    capacity = rng.randint(0, 5 * size) if size else rng.randint(0, 10)
    return {"weights": weights, "values": values, "capacity": capacity}
