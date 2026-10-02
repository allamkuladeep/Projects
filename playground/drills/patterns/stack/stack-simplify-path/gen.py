PARTS = ["", ".", "..", "..", "a", "b", "c", "home", "usr", "x_1", "...", "a.b", "..x"]


def gen(rng, size):
    segs = [rng.choice(PARTS) for _ in range(size)]
    path = "/" + "/".join(segs)
    if rng.random() < 0.3:
        path += "/"
    return {"path": path}
