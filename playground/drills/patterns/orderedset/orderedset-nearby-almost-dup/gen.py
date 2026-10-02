def gen(rng, size):
    span = rng.choice([10, 10**4, 10**9])
    nums = [rng.randint(-span, span) for _ in range(size)]
    index_diff = rng.choice([1, 2, rng.randint(1, max(1, size)), rng.randint(1, 10000)])
    value_diff = rng.choice([0, rng.randint(0, 3), rng.randint(0, span // max(1, size)), rng.randint(0, 10**9)])
    return {"nums": nums, "index_diff": index_diff, "value_diff": value_diff}
