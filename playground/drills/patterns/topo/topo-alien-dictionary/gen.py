def gen(rng, size):
    k = rng.randint(1, 26)
    alphabet = rng.sample("abcdefghijklmnopqrstuvwxyz", k)
    rank = {c: i for i, c in enumerate(alphabet)}
    n = max(1, size)
    words = ["".join(rng.choice(alphabet) for _ in range(rng.randint(1, 6))) for _ in range(n)]
    words.sort(key=lambda w: [rank[c] for c in w])
    r = rng.random()
    if r < 0.2 and n >= 2:
        i = rng.randrange(n - 1)
        words[i], words[i + 1] = words[i + 1], words[i]
    elif r < 0.3:
        w = "".join(rng.choice(alphabet) for _ in range(rng.randint(2, 6)))
        i = rng.randrange(len(words) + 1)
        words[i:i] = [w, w[:-1]]
        words = words[:1000]
    return {"words": words}
