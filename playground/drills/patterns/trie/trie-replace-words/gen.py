def _word(rng, letters, lo, hi):
    return "".join(rng.choice(letters) for _ in range(rng.randint(lo, hi)))


def gen(rng, size):
    letters = "abcd"[:rng.randint(2, 4)]
    roots = [_word(rng, letters, 1, 4) for _ in range(rng.randint(1, min(100, size // 10 + 1)))]
    words = [_word(rng, letters, 1, 8) for _ in range(max(1, size))]
    return {"dictionary": roots, "sentence": " ".join(words)}
