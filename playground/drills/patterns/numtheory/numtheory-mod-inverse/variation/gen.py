def gen(rng, size):
    p = rng.choice([2, 3, 7, 11, 13, 101, 1009, 10007, 998244353, 1000000007])
    return {"n": max(1, min(size, p - 1)), "p": p}
