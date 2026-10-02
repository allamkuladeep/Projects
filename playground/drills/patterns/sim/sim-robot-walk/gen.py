def gen(rng, size):
    cmds = [rng.choice([-2, -1, rng.randint(1, 9), rng.randint(1, 9)]) for _ in range(size)]
    B = rng.choice([5, 20, 100])
    obs = set()
    for _ in range(rng.randint(0, size)):
        p = (rng.randint(-B, B), rng.randint(-B, B))
        if p != (0, 0):
            obs.add(p)
    return {"commands": cmds, "obstacles": [list(p) for p in sorted(obs)]}
