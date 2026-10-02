def gen(rng, size):
    letters = "abcdefghijklmnopqrstuvwxyz"
    words = ["".join(rng.choice(letters) for _ in range(rng.randint(1, 6))) for _ in range(size)]
    return {"chars": list(" ".join(words))}
