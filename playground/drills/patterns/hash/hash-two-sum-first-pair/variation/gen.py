def gen(rng, size):
    bound = max(3, size // 4)
    nums = [rng.randint(-bound, bound) for _ in range(size)]
    target = rng.randint(-2 * bound, 2 * bound)
    return {"nums": nums, "target": target}
