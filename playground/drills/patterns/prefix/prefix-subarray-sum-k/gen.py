def gen(rng, size):
    nums = [rng.randint(-10, 10) for _ in range(size)]
    return {"nums": nums, "k": rng.randint(-20, 20)}
