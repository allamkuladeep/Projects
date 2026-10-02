def gen(rng, size):
    exp = rng.getrandbits(size) if size else 0
    base = rng.choice([0, 1, 2, rng.randint(0, 10**9)])
    mod = rng.choice([1, 2, 1000000007, 998244353, rng.randint(1, 10**9 + 7)])
    return {"base": base, "exp": exp, "mod": mod}
