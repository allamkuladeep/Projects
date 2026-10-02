def gen(rng, size):
    letters = rng.choice(["a", "ab", "abc", "abcdefghij"])
    return {"s": "".join(rng.choice(letters) for _ in range(max(1, size)))}
