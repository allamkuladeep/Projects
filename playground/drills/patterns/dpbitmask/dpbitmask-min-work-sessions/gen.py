def gen(rng, size):
    st = rng.randint(1, 15)
    return {"tasks": [rng.randint(1, st) for _ in range(size)], "session_time": st}
