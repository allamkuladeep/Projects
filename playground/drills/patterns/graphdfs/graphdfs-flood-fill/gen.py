def gen(rng, size):
    R, C = rng.randint(1, max(1, size)), rng.randint(1, max(1, size))
    k = rng.randint(1, 3)
    image = [[rng.randint(0, k) if rng.random() < 0.4 else 0 for _ in range(C)] for _ in range(R)]
    return {"image": image, "sr": rng.randrange(R), "sc": rng.randrange(C), "color": rng.randint(0, 3)}
