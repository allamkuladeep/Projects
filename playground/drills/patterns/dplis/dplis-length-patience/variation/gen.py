def gen(rng, size):
    span = rng.choice([3, 1000, 10**9])
    nums = rng.choices(range(-span, span + 1), k=size)
    if rng.random() < 0.2:
        nums.sort(reverse=rng.random() < 0.5)
    return {"nums": nums}
