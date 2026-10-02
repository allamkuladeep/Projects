def gen(rng, size):
    shift = rng.choice([-30, 0, 0, 30])
    nums = [max(-100, min(100, rng.randint(-100, 100) + shift)) for _ in range(max(1, size))]
    return {"nums": nums}
