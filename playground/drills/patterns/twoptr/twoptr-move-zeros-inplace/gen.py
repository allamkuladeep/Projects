def gen(rng, size):
    zero_rate = rng.choice([0.0, 0.1, 0.3, 0.6, 1.0])
    nums = [0 if rng.random() < zero_rate else rng.randint(-10**9, 10**9) for _ in range(size)]
    return {"nums": nums}
