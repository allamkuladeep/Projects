def gen(rng, size):
    top = rng.choice([5, 100, 10**5])
    ws = rng.choices(range(1, top + 1), k=size)
    hs = rng.choices(range(1, top + 1), k=size)
    return {"envelopes": [[w, h] for w, h in zip(ws, hs)]}
