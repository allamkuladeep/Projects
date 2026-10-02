def gen(rng, size):
    n = max(1, size)
    digits = rng.choice(["0123456789", "019", "12", "0000123"])
    num = [rng.choice(digits) for _ in range(n)]
    if n > 1 and num[0] == "0":
        num[0] = rng.choice("123456789")
    k = rng.randint(0, n)
    return {"num": "".join(num), "k": k}
