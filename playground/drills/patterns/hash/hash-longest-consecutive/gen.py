def gen(rng, size):
    bound = 2 * size + 5
    nums = [rng.randint(-bound, bound) for _ in range(size)]
    return {"nums": nums}
